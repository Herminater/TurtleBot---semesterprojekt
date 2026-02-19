from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
from geometry_msgs.msg import TwistStamped
import rclpy


class Motor:
    def __init__(self):
        rclpy.init()
        self.node = rclpy.create_node('test')
        self.qos = QoSProfile(depth=10)
        self.pub = self.node.create_publisher(Twist, 'cmd_vel', qos)
        self.twist = Twist()

        self.twist.linear.x = 0.0
        self.twist.linear.y = 0.0
        self.twist.angular.z = 0.0

    def new_lin_vel(self,lin_x):
        Twist.linear.x = lin_x

    def new_ang_vel(self,ang_x):
        Twist.angular.z = ang_x
