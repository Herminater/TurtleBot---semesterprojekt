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

        self.curr_lin = 0.0
        self.curr_ang = 0.0

    def new_lin_vel(self,lin_x):
        print(f"Sætter lin vel til {lin_x}")
        self.curr_lin = self.new_ang_vel
        self.twist.linear.x = lin_x
        self.pub.publish(self.twist)

    def new_ang_vel(self,ang_x):
        print(f"Sætter ang vel til {ang_x}")
        self.curr_ang = ang_x
        self.twist.angular.z = ang_x
        self.pub.publish(self.twist)

