# Turtlebot
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from rclpy.qos import qos_profile_sensor_data
from measure_file import *
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile, ReliabilityPolicy
from geometry_msgs.msg import TwistStamped

# other
import math
import time
import random as randi

# LED
import smbus
from gpiozero import LED


## dette er versionen der næsten altid virker og som der er filmet tests på

class turtlebot(Node):
    def __init__(self):

        ###################
        # robot init:
        ###################
        
        rclpy.init()
        self.node = rclpy.create_node('test')
        self.qos = QoSProfile(depth=10)
        self.pub = self.node.create_publisher(Twist, 'cmd_vel', self.qos)
        self.twist = Twist()

        #####################
        # farvesensor init
        #####################

        self.bus = smbus.SMBus(1)
        self.bus.write_byte_data(0x44, 0x01, 0x05)

        
        #####################
        # led 
        #####################

        self.led = LED(17)

        ####################
        # data and function init
        ####################

        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.update_lidar_data, qos_profile=qos_profile_sensor_data)
        self.publisher_ = self.create_subscription(Odometry, '/odom', self.opdater_speed, QoSProfile(depth=10,reliability=ReliabilityPolicy.BEST_EFFORT))

        # lidar data
        self.data = None
        
        # data split
        self.ranges = None
        self.angle_min = None
        self.angle_increment = None

        # timers for data-function and random-move
        self.timer = self.create_timer(0.2 , self.action)
        self.random = self.create_timer(10.0 , self.random_move)
        self.print_stat = self.create_timer(1.0 , self.print_stats)


        ################
        # nav 
        ################

        self.front = None
        self.frontleft = None
        self.left = None
        self.frontright = None
        self.right = None

        self.go_left = False
        self.start = None
        self.last_time_point = None
        self.curr_speed = None

        ################
        # Avg speed, colls and victims
        ################ 

        self.tot_dist = 0
        self.dist = 0
        self.avg_speed = 0
        self.coll_count = 0
        self.victim_count = 0
        self.not_confirmed_victims = 0

        self.last_victim = False

    def action(self):
        if self.ranges == None:
            return

        self.handle_data()
        self.move()
        self.update_victim_count()

    def update_lidar_data(self, msg):
        self.ranges = msg.ranges
        self.angle_min = msg.angle_increment
        self.angle_increment = msg.angle_increment  
        
    def opdater_speed(self, msg):
        if (self.start == None):
            self.start = time.time()
            self.last_time_point = time.time()
            self.curr_speed = msg.twist.twist.linear.x
        else:
            elapsed_time = time.time() - self.last_time_point
            self.tot_dist += abs((self.curr_speed) * (elapsed_time))
            self.last_time_point = time.time()
            self.curr_speed = msg.twist.twist.linear.x

        self.avg_speed = round(abs(self.tot_dist / (time.time() - self.start)),3)
        # print(f"Average vel is {abs(self.tot_dist / (time.time() - self.start))} from {self.tot_dist}m and {time.time()-self.start}")
        

    def handle_data(self):

        # konstanter
        self.length = len(self.ranges)

        # failsafe bools: we are too close to something
        self.empty_front = True if len([x for x in self.ranges[self.length//2-10:self.length//2+10] if math.isnan(x)]) > 12 else False
        self.empty_right = True if len([x for x in self.ranges[self.length//2-65:self.length//2-35] if math.isnan(x)]) > 12 else False
        self.empty_left = True if len([x for x in self.ranges[self.length//2+35:self.length//2+55] if math.isnan(x)]) > 12 else False

        # min dist for front 120 degrees
        self.front = min([x for x in self.ranges[self.length//2-15:self.length//2+15] if not math.isnan(x)]+ [10])
        self.frontright = min([x for x in self.ranges[self.length//2-41:self.length//2-15] if not math.isnan(x)]+ [10])
        self.frontleft = min([x for x in self.ranges[self.length//2+15:self.length//2+41] if not math.isnan(x)]+ [10])
        
        # what direction is the most free
        self.free_left = [x for x in self.ranges[self.length//2+10 : self.length//2+51] if x < 0.35]
        self.free_right = [x for x in self.ranges[self.length//2-51 : self.length//2-10 ] if x < 0.35]
        self.front_area = [x for x in self.ranges[self.length//2-61 : self.length//2+61] if x < 0.3]

        # bool used for direction
        self.go_left = True if len(self.free_left) < len(self.free_right) else False

    # max ranges from https://github.com/ROBOTIS-GIT/turtlebot3/blob/main/turtlebot3_teleop/turtlebot3_teleop/script/teleop_keyboard.py
    #   BURGER_MAX_LIN_VEL = 0.22
    #   BURGER_MAX_ANG_VEL = 2.84 
    def set_speed_linear(self, add):
        if abs(add) >= 0.2:
            self.twist.linear.x = -0.2
        else:
            self.twist.linear.x = add

    def set_angular_speed(self, add):
        if abs(add) >= 1.7:
            self.twist.angular.z = 1.0
        else:
            self.twist.angular.z = add
    # note til mig selv. Gør front left og front right bedre til at tjekke lige ved siden af robotten så den ikke rammer kasser ved sving

    def move(self):
        ################
        # failsafe 
        ################
        
        #explained: if something is too close to measure:
        if (self.empty_front):
            self.set_speed_linear(0.1)
            self.set_angular_speed(0.0)
            self.coll_count +=1

        elif self.empty_right:
            self.set_angular_speed(0.5)
            self.set_speed_linear(0.0)
            self.coll_count +=1


        elif self.empty_left:
            self.set_angular_speed(-0.5)
            self.set_speed_linear(0.05)
            self.coll_count +=1


        elif (self.front < 0.18 or self.empty_front): # Hvis vi er for tæt, men fortsat ikke helt ved muren, skal vi bakke og dreje
            self.set_speed_linear(0.1)
            self.set_angular_speed(0.0)
            self.coll_count +=1



        ###################
        # normal nav
        ###################
        
        # TJEK HVORDAN FRONT_AREA VIRKER: HER TJEKKES OM FRONT ER TÆT EN GANG FOR MEGET

        # SELF:FRONT, FONT_LEFT; FRONT_RIGHT KAN ÆNDRES TIL 0.2 istedet for 0.5
        elif (self.front < 0.25 and len(self.front_area) > 5) : # hvis vi er mellem 0.2 og 0.4 begynder vi at dreje mod mest frie retning
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed((1 if self.go_left else -1 )*((1/(2*self.front))-1.2)) #1.2

        elif (self.frontleft < 0.25):
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(-0.7)

        elif (self.frontright < 0.25):
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(0.7)

        else: 
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(0.0)
        
        self.pub.publish(self.twist)

    def random_move(self):
        self.set_angular_speed(-1.5 if randi.randint(0,2) == 1 else 1.5)
        self.set_speed_linear(0.0)
        self.pub.publish(self.twist)
        time.sleep(1.0)


    def get_color(self):
        # retrieve colors from pin
        b_red_high = self.bus.read_byte_data(0x44, 0x0C) # red forklaret af christian P
        b_red_low = self.bus.read_byte_data(0x44, 0x0B)
        red = (float(((b_red_high << 8) + b_red_low)) / 65535) * 255
        
        b_blue_high = self.bus.read_byte_data(0x44, 0x0E) # blue
        b_blue_low = self.bus.read_byte_data(0x44, 0x0D) 
        blue = (float(((b_blue_high << 8) + b_blue_low)) / 65535) * 255
        
        b_green_high = self.bus.read_byte_data(0x44, 0x0A) # green
        b_green_low = self.bus.read_byte_data(0x44, 0x09) 
        green = (float(((b_green_high << 8) + b_green_low)) / 65535) * 255

        # due to a faulty something we have created this monster that only detects red
        if (blue > red and blue > green):
            return True
        else:
            return False

    def update_victim_count(self):

        victim_found = self.get_color()
        if victim_found and self.last_victim:
            # print("################")
            # print("Victim was found")
            # print("################")
            self.led.on()
            self.last_victim = False
            self.not_confirmed_victims -= 1
            self.victim_count += 1
            

        elif victim_found:
            # print("################")
            # print("Possible victim was found")
            # print("################")
            self.last_victim = True
            self.not_confirmed_victims += 1
        else:
            self.led.off()
            self.last_victim = False


    def print_stats(self):
        print()
        print("#####################################################")
        print()
        print(f"Turtlebot has had {self.coll_count} situations where its failsafe was used to avoid collision")
        print(f"Turtlebot has found {self.not_confirmed_victims} possible victims(s) and {self.victim_count} confirmed victim(s)")
        print(f"Turtlebot has had an average speed of {self.avg_speed} whiile running")
        print()
        print("#####################################################")
        print()
def main():
    t = turtlebot()
    rclpy.spin(t)

main()