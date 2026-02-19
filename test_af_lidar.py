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


print("Sætter linear x til 100")


twist.linear.x = 0.0
twist.linear.y = 0.0
twist.angular.z = 0.0
dir = 0

map = [[0 for x in range(41)] for y in range(41)]
map[20][20] = "H"
i = 0


turn_time = 1
add = 10
vinkelhastighed = ((2*math.PI)/(360/add))/turn_time

while i<360/add:

        distance = measure()
        y = 20 # udgangspunkt for robot
        x = 20
        x_cord = round(math.cos(dir)*distance) // 20 # ændring i x
        y_cord = round(math.sin(dir)*distance) // 20

        x += x_cord
        y += y_cord

        dir += 10
        print(f"placing X at {x},{y}")
        map[x][y] = "X"

        twist.angular.z = vinkelhastighed
        pub.publish(twist)
        time.sleep(turn_time)
        twist.angular.z = 0.0
        pub.publish(twist)

        i += 1

for m in map:
     print(m)








