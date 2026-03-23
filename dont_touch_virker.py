# Turtlebot
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from rclpy.qos import qos_profile_sensor_data
from measure_file import *
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
from geometry_msgs.msg import TwistStamped

# other
import math
import time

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
        # led = LED(17)

        ####################
        # data and function init
        ####################

        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.listener_callback, qos_profile=qos_profile_sensor_data)
        self.data = None
        self.timer = self.create_timer(0.2 , self.update_data)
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

    def update_data(self):
        self.move()
        test = self.get_color()
        if test:
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")


        # if self.ranges:
        #     print("UPDATE")
        #     self.x_original, self.y_original, self.x_final, self.y_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)


    def listener_callback(self, msg):
        # print("Fetching new data")
        self.ranges = msg.ranges
        self.angle_min = msg.angle_increment
        self.angle_increment = msg.angle_increment  
        
    
    def handle_data(self):
        # print("Handling data")
        self.length = len(self.ranges)
        # print(self.length)
        self.empty_front = True if len([x for x in self.ranges[self.length//2-10:self.length//2+10] if math.isnan(x)]) > 12 else False
        self.empty_right = True if len([x for x in self.ranges[self.length//2-85:self.length//2-66] if math.isnan(x)]) > 12 else False
        self.empty_left = True if len([x for x in self.ranges[self.length//2+66:self.length//2+85] if math.isnan(x)]) > 12 else False

        self.front = min([x for x in self.ranges[self.length//2-10:self.length//2+10] if not math.isnan(x)]+ [10])
        self.frontright = min([x for x in self.ranges[self.length//2-31:self.length//2-11] if not math.isnan(x)]+ [10])
        self.frontleft = min([x for x in self.ranges[self.length//2+11:self.length//2+31] if not math.isnan(x)]+ [10])
        self.right = min([x for x in self.ranges[self.length//2-62:self.length//2-32] if not math.isnan(x)]+ [10])
        self.left = min([x for x in self.ranges[self.length//2+32:self.length//2+62] if not math.isnan(x)]+ [10])
        self.backright = min([x for x in self.ranges[self.length//2-83:self.length//2-63] if not math.isnan(x)]+ [10])
        self.backleft=min([x for x in self.ranges[self.length//2+63:self.length//2+83] if not math.isnan(x)]+ [10])


        self.free_left = [x for x in self.ranges[self.length//2+10 : self.length//2+91] if x < 0.4]
        self.free_right = [x for x in self.ranges[self.length//2-91 : self.length//2-10 ] if x <0.4]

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
        

    def move(self):
        if self.ranges == None:
            return
        self.handle_data()

        print(self.backright, self.right, self.frontright)
        if (self.backright < 0.3 and not self.right < 0.3 and not self.frontright < 0.2):
            print("HJØRNE")
            self.set_speed_linear(0.0)
            self.set_angular_speed(-1.6)

        ##############
        ## FAILSAFE
        ##############

        elif (self.empty_front):
            print("BACK")
            self.set_speed_linear(0.1)
            self.set_angular_speed(0.0)
        elif self.empty_left and self.empty_right:
            print("DONE")
            self.set_speed_linear(0.0)
            self.set_angular_speed(0.0)
        elif self.empty_right:
            print("RIGHT")
            self.set_angular_speed(0.5)
            self.set_speed_linear(0.05)

        elif self.empty_left:
            print("LEFT")
            self.set_angular_speed(-0.5)
            self.set_speed_linear(0.05)

        elif (self.front < 0.2): # Hvis vi er for tæt, men fortsat ikke helt ved muren, skal vi bakke og dreje
            print("1")
            self.set_speed_linear(0.1)
            self.set_angular_speed((1 if self.go_left else -1 )*((1/(2*self.front))-1.2))

        elif self.front > 0.3 and self.frontright < 0.2: # ret mod venstre
            # print("Front right", self.frontright)
            print("2")
            self.set_angular_speed(0.5)
        elif self.front > 0.3 and self.frontleft < 0.2: # ret mod højre
            # print("Front left", self.frontleft)
            print("3")
            self.set_angular_speed(-0.5)
            
        elif (self.front > 0.2 and self.front < 0.4): # hvis vi er mellem 0.2 og 0.4 begynder vi at dreje mod mest frie retning
            print("4")
            self.set_speed_linear(-(self.front-0.2))
            self.set_angular_speed((1 if self.go_left else -1 )*((1/(2*self.front))-1.2))
        else:                                         # Ellers kører vi fremad
            print("5")
            self.set_speed_linear(-(self.front-0.2))
            self.set_angular_speed(0.0)

        
        
        self.pub.publish(self.twist)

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
            print("red")
            res = True
            return True
        else:
            print("Ikke rød")
       
        

        # save the last 3 values
        self.red3 = self.red2
        self.red2 = self.red1
        self.red1 = res

        # if last 3 values are red, we must be seeing red:)
        if (self.red1 and self.red2 and self.red3): # kan gøres bedre ved at gemme flere readings og så sige fx red = 4/6 røde
            return True
        else:
            return False
    
    def turn_on_off_LED(self):
        if self.get_color():
            self.led.on()
        else:
            self.led.off()


def main():
    t = turtlebot()
    rclpy.spin(t)

main()