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

import threading

rclpy.init()
node = rclpy.create_node('test')
qos = QoSProfile(depth=10)
pub = node.create_publisher(Twist, 'cmd_vel', qos)
twist = Twist()


twist.linear.x = 0.0
twist.linear.y = 0.0
twist.angular.z = 0.0
distance = 0


# qos = QoSProfile(depth=10)
class listener(Node):
    def __init__(self):
        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.listener_callback, qos_profile=qos_profile_sensor_data )

    def listener_callback(self, msg):
        # print("Here")
        distance = msg.ranges[len(msg.ranges)//2]
        # self.shutdown()
        # print(distance)
        # print(msg.ranges)
        # print(msg.angle_min)
        # print(msg.angle_increment)
        # move()
        # time.sleep(1)
        # print((msg.angle_min, msg.angle_max))
        # print(msg.ranges[len(msg.ranges)//2])
        # distance = msg.ranges[len(msg.ranges)//2]



def dims():
    t = listener()
    rclpy.spin_once(t)




def move():
    print(distance)
    if distance < 0.20:
        twist.linear.x = 0.1
        pub.publish(twist)
        twist.linear.x = 0.0
        pub.publish(twist)

    elif distance < 0.30:
        twist.angular.z = 0.314
        pub.publish(twist)
        twist.angular.z = 0.0
        pub.publish(twist)
                
    else:
        twist.linear.x = -0.1
        pub.publish(twist)
        twist.linear.x = 0.0
        pub.publish(twist)

            



t2 = threading.Thread(target=move, args=())
# t2.start()

def func():
    t = listener()
    rclpy.spin(t)


while True:
    func()
    print("hjfdks")
    time.sleep(1)