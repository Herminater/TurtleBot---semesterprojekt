from measure_file import *
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
from geometry_msgs.msg import TwistStamped
import rclpy

rclpy.init()
node = rclpy.create_node('test')
qos = QoSProfile(depth=10)
pub = node.create_publisher(Twist, 'cmd_vel', qos)
twist = Twist()


twist.linear.x = 0.0
twist.linear.y = 0.0
twist.angular.z = 0.0

while True:
        distance = measure()

        if distance < 20:
            twist.linear.x = 0.1
            pub.publish(twist)
            time.sleep(1)
            twist.linear.x = 0.0
            pub.publish(twist)

        elif distance < 40:
            twist.angular.z = 0.314
            pub.publish(twist)
            time.sleep(5)
            twist.angular.z = 0.0
            pub.publish(twist)
             
        else:
            twist.linear.x = -0.1
            pub.publish(twist)
            
            time.sleep(1)
            twist.linear.x = 0.0
            pub.publish(twist)

            
        time.sleep(1)


