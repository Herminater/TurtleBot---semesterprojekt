import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from rclpy.qos import qos_profile_sensor_data
# from rclpy.qos import QosPorfile

from measure_file import *
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
from geometry_msgs.msg import TwistStamped
import rclpy
import math
from note_used.ny_map import *


# qos = QoSProfile(depth=10)
class listener(Node):
    def __init__(self):
        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.listener_callback, qos_profile=qos_profile_sensor_data)
        self.data = None
        self.timer = self.create_timer(1 , self.map_update)
        self.plotclass = plotter()

    def map_update(self):
        print("UPDATE")
        if self.data:
            self.plotclass.ranges = self.data.ranges
            self.plotclass.angle_min = self.data.angle_increment
            self.plotclass.angle_increment = self.data.angle_increment

            self.plotclass.run_flere_plots()
            time.sleep(0.3)
        
        # with open("demofile.txt", "a") as f:
        #     for item in self.data.ranges:
        #         f.write(str(item)+" ")
        #     f.write("MIN ")
        #     f.write(str(self.data.angle_min)+ " ")
        #     f.write("INCREMENT ")
        #     f.write(str(self.data.angle_increment)+ " ")
        #     f.write("NEXT ")

            
            
        
    def listener_callback(self, msg):
        self.data = msg
        print("New data")



def main():
    rclpy.init()
    node = rclpy.create_node('test')
    qos = QoSProfile(depth=10)
    pub = node.create_publisher(Twist, 'cmd_vel', qos)
    twist = Twist()

    t = listener()
    rclpy.spin(t)



if __name__=='__main__':
    main()