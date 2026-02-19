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
    print("Sætter linear x til 100")

    twist.linear.x = 0.0
    twist.linear.y = 0.0
    twist.linear.z = 0.0

    pub.publish(twist)
    time.sleep(1)


