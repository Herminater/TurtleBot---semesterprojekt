from geometry_msgs.msg import Twist
from geometry_msgs.msg import TwistStamped
import rclpy
from rclpy.qos import QoSProfile
import os
import time
rclpy.init()
node = rclpy.create_node('test')
qos = QoSProfile(depth=10)
pub = node.create_publisher(Twist, 'cmd_vel', qos)
twist = Twist()


while True: 
    print("Stopper")
    twist.linear.x = 0.0
    twist.linear.y = 0.0
    twist.angular.z = 0.0

    pub.publish(twist)

    time.sleep(3)
    print("Starter")

    # twist.linear.x = -0.105
    twist.linear.x = 0.0
    twist.linear.y = 0.0
    twist.angular.z = 1.62
    # twist.angular.z = 1.57



    pub.publish(twist)
    time.sleep(1.0)


