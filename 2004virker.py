# Turtlebot
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Imu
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



anim = None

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
        self.red1 = False
        self.red2 = False
        self.red3 = False
        self.led = LED(17)

        ####################
        # data and function init
        ####################

        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.listener_callback, qos_profile=qos_profile_sensor_data)
        self.publisher_ = self.create_subscription(Odometry, '/odom', self.listener_callback2, QoSProfile(depth=10,reliability=ReliabilityPolicy.BEST_EFFORT))
        # self.publisher_ = self.create_subscription(Imu, '/imu', self.listener_callback3, QoSProfile(depth=10))

        
        self.data = None
        self.timer = self.create_timer(0.2 , self.update_data)
        self.random = self.create_timer(10.0 , self.random_move)

        
        # self.plotter = self.create_timer(1, self.move)
        # self.color = self.create_timer(1,self.get_color)

        self.ranges = None
        self.angle_min = None
        self.angle_increment = None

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

        self.tot_dist = 0
        self.dist = 0
        self.coll_count = 0
        self.red_count = 1

    def update_data(self):
        self.move()
        test = self.get_color()
        if test:
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            self.led.on()
        else:
            self.led.off()


        # if self.ranges:
        #     print("UPDATE")
        #     self.x_original, self.y_original, self.x_final, self.y_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)


    def listener_callback(self, msg):
        # print("Fetching new data")
        self.ranges = msg.ranges
        self.angle_min = msg.angle_increment
        self.angle_increment = msg.angle_increment  
        
    def listener_callback2(self, msg):
        # print(msg.twist.twist.linear.x)

        if (self.start == None):
            self.start = time.time()
            self.last_time_point = time.time()
            self.curr_speed = msg.twist.twist.linear.x
        else:
            elapsed_time = time.time() - self.last_time_point
            self.tot_dist += abs((self.curr_speed) * (elapsed_time))
            self.last_time_point = time.time()
            self.curr_speed = msg.twist.twist.linear.x

        # print(f"Average vel is {abs(self.tot_dist / (time.time() - self.start))} from {self.tot_dist}m and {time.time()-self.start}")

    # def listener_callback3(self, msg):
    #     print("ACCELERATION")
    #     print(math.sqrt((msg.linear_acceleration.x)**2 + msg.linear_acceleration.y**2))

    #     if (math.sqrt((msg.linear_acceleration.x)**2 + msg.linear_acceleration.y**2) > 1.5):
    #         print() 
    #         print("BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBbb")
    #         print()
        

    def handle_data(self):
        # print("Handling data")
        self.length = len(self.ranges)
        # print(self.length)
        self.empty_front = True if len([x for x in self.ranges[self.length//2-10:self.length//2+10] if math.isnan(x)]) > 12 else False
        self.empty_right = True if len([x for x in self.ranges[self.length//2-65:self.length//2-35] if math.isnan(x)]) > 12 else False
        self.empty_left = True if len([x for x in self.ranges[self.length//2+35:self.length//2+55] if math.isnan(x)]) > 12 else False
        self.empty_back = True if len([x for x in self.ranges[self.length//2+35:self.length//2+55] if math.isnan(x)]) > 12 else False

        

        self.front = min([x for x in self.ranges[self.length//2-15:self.length//2+15] if not math.isnan(x)]+ [10])
        self.frontright = min([x for x in self.ranges[self.length//2-41:self.length//2-15] if not math.isnan(x)]+ [10])
        self.frontleft = min([x for x in self.ranges[self.length//2+15:self.length//2+41] if not math.isnan(x)]+ [10])
        self.right = min([x for x in self.ranges[self.length//2-62:self.length//2-32] if not math.isnan(x)]+ [10])
        self.left = min([x for x in self.ranges[self.length//2+32:self.length//2+62] if not math.isnan(x)]+ [10])
        self.backright = min([x for x in self.ranges[self.length//2-83:self.length//2-63] if not math.isnan(x)]+ [10])
        self.backleft=min([x for x in self.ranges[self.length//2+63:self.length//2+83] if not math.isnan(x)]+ [10])



        self.free_left = [x for x in self.ranges[self.length//2+10 : self.length//2+51] if x < 0.35]
        self.free_right = [x for x in self.ranges[self.length//2-51 : self.length//2-10 ] if x <0.35]

        self.front_area = [x for x in self.ranges[self.length//2-61 : self.length//2+61] if x < 0.3]

        self.nearest_right_dist = 0
        self.nearest_right_index = 0
        self.nearest_left_dist = 0
        self.nearest_left_index = 0


        

        # nærmeste obstacle 
        for i in range(self.length//2+21, self.length):
            if self.ranges[i] > 0.2:
                self.nearest_right_dist = self.ranges[i]
                self.nearest_right_index = i
                break


        for i in range(self.length//2-21, 0, -1):
            if self.ranges[i] > 0.2:
                self.nearest_left_dist = self.ranges[i]
                self.nearest_left_index = i
                break
        
        self.go_left = True if len(self.free_left) < len(self.free_right) else False


        # print("NEAREST ", self.nearest_left_index, self.nearest_right_index)



    # max ranges from https://github.com/ROBOTIS-GIT/turtlebot3/blob/main/turtlebot3_teleop/turtlebot3_teleop/script/teleop_keyboard.py
    #   BURGER_MAX_LIN_VEL = 0.22
    #   BURGER_MAX_ANG_VEL = 2.84 
    def set_speed_linear(self, add):
        # print("Linear",add)
        if abs(add) >= 0.2:
            self.twist.linear.x = -0.2
        else:
            self.twist.linear.x = add

    def set_angular_speed(self, add):
        # print("Angular",add)

        if abs(add) >= 1.7:
            self.twist.angular.z = 1.0
        else:
            self.twist.angular.z = add
    # note til mig selv. Gør front left og front right bedre til at tjekke lige ved siden af robotten så den ikke rammer kasser ved sving

    def move(self):
        speed_lin = 0.1
        if self.ranges == None:
            return
        self.handle_data()

        if (self.empty_front):
            print("BACK")
            self.set_speed_linear(0.1)
            self.set_angular_speed(0.0)
        elif self.empty_right:
            print("RIGHT")
            self.set_angular_speed(0.5)
            self.set_speed_linear(0.0)

        elif self.empty_left:
            print("LEFT")
            self.set_angular_speed(-0.5)
            self.set_speed_linear(0.05)

        elif (self.front < 0.18 or self.empty_front): # Hvis vi er for tæt, men fortsat ikke helt ved muren, skal vi bakke og dreje
            print("REVERSING")
            self.set_speed_linear(0.1)
            self.set_angular_speed(0.0)

        elif (self.front < 0.2 and len(self.front_area) > 5) : # hvis vi er mellem 0.2 og 0.4 begynder vi at dreje mod mest frie retning
            # print("TURNING")
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed((1 if self.go_left else -1 )*((1/(2*self.front))-1.2)) #1.2

        elif (self.frontleft < 0.2):
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(-0.7)

        elif (self.frontright < 0.2):
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(0.7)

        else:                                         # Ellers kører vi fremad
            # print("DRIVING")
            self.set_speed_linear(-(self.front-0.1))
            self.set_angular_speed(0.0)
        
        # print(self.twist.angular.z)
        self.pub.publish(self.twist)

    def random_move(self):
        print("RANDOM")
        self.set_angular_speed(-1.5 if randi.randint(0,2) == 1 else 1.5)
        self.set_speed_linear(0.0)
        self.pub.publish(self.twist)
        time.sleep(1.0)


    def get_color(self):
        # retrieve colors from pin, True
        b_red_high = self.bus.read_byte_data(0x44, 0x0C) # red forklaret af christian P
        b_red_low = self.bus.read_byte_data(0x44, 0x0B)
        red = (float(((b_red_high << 8) + b_red_low)) / 65535) * 255
        
        b_blue_high = self.bus.read_byte_data(0x44, 0x0E) # blue
        b_blue_low = self.bus.read_byte_data(0x44, 0x0D) 
        blue = (float(((b_blue_high << 8) + b_blue_low)) / 65535) * 255
        
        b_green_high = self.bus.read_byte_data(0x44, 0x0A) # green
        b_green_low = self.bus.read_byte_data(0x44, 0x09) 
        green = (float(((b_green_high << 8) + b_green_low)) / 65535) * 255

        res = False
        # print(red, blue, green)
        # due to a faulty something we have created this monster that only detects red
        if (blue > red and blue > green):
            # print("red")
            res = True
            return True
        else:
            # print("Ikke rød")
            pass



def main():
    t = turtlebot()
    rclpy.spin(t)

main()