from geometry_msgs.msg import Twist
from geometry_msgs.msg import TwistStamped
import rclpy
from rclpy.qos import QoSProfile
import os
import math

# afstand
import time
import RPi.GPIO as GPIO

#led
# from gpiozero import LED

# setup
GPIO.setmode(GPIO.BCM)

# Define GPIO to use on Pi
GPIO_TRIGECHO = 18

print("Ultrasonic Measurement")

# Set pins as output and input
GPIO.setup(GPIO_TRIGECHO,GPIO.OUT)  # Initial state as output

# Set trigger to False (Low)
GPIO.output(GPIO_TRIGECHO, False)    


def measure():
  # This function measures a distance
  # Pulse the trigger/echo line to initiate a measurement
    GPIO.output(GPIO_TRIGECHO, True)
    time.sleep(0.00001)
    GPIO.output(GPIO_TRIGECHO, False)
  #ensure start time is set in case of very quick return
    start = time.time()

  # set line to input to check for start of echo response
    GPIO.setup(GPIO_TRIGECHO, GPIO.IN)
    while GPIO.input(GPIO_TRIGECHO)==0:
        start = time.time()

  # Wait for end of echo response
    while GPIO.input(GPIO_TRIGECHO)==1:
        stop = time.time()
  
    GPIO.setup(GPIO_TRIGECHO, GPIO.OUT)
    GPIO.output(GPIO_TRIGECHO, False)

    elapsed = stop-start
    distance = (elapsed * 34300)/2.0
    time.sleep(0.1)
    return distance


rclpy.init()
node = rclpy.create_node('test')
qos = QoSProfile(depth=10)
pub = node.create_publisher(Twist, 'cmd_vel', qos)
twist = Twist()


print("Sætter linear x til 100")


twist.linear.x = 0.0
twist.linear.y = 0.0
twist.angular.z = 0.0
# while True:
#     t = float(input("Input"))
#     twist.linear.x = 0.0
#     twist.linear.y = 0.0
#     twist.angular.z = t
#     pub.publish(twist)

#     time.sleep(5)

#     twist.linear.x = 0.0
#     twist.linear.y = 0.0
#     twist.angular.z = 0.0

#     pub.publish(twist)
#     time.sleep(1)

dir = 0

map = [[0 for x in range(41)] for y in range(41)]
map[20][20] = "H"
i = 0

while i<4:

        distance = measure()
        print(distance)

        y = 20
        x = 20

        # math.cos(dir)*
        # math.sin(dir)*

        x_cord = round(math.cos(dir)*distance) // 20
        y_cord = round(math.cos(dir)*distance) // 20

        # if dir==0:
        #      y -= y_cord
        # elif dir==90:
        #      x -= x_cord
        # elif dir == 180:
        #     y += y_cord
        # elif dir == 270:
        #     x += x_cord
             
        print(x)
        print(y)

        dir += 90

        print(f"placing X at {x},{y}")
        map[x][y] = "X"

        twist.angular.z = 0.314
        pub.publish(twist)
        time.sleep(5)
        twist.angular.z = 0.0
        pub.publish(twist)
        i += 1

for m in map:
     print(m)








