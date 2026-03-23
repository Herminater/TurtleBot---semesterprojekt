import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from rclpy.qos import qos_profile_sensor_data
from measure_file import *
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
from geometry_msgs.msg import TwistStamped
import math
from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt

anim = None

class turtlebot(Node):
    def __init__(self):

        ###################
        # robot:
        ###################
        
        rclpy.init()
        self.node = rclpy.create_node('test')
        self.qos = QoSProfile(depth=10)
        self.pub = self.node.create_publisher(Twist, 'cmd_vel', self.qos)
        self.twist = Twist()

        ####################
        # init 
        ####################

        super().__init__('lol')
        self.sub = self.create_subscription(LaserScan, 'scan', self.listener_callback, qos_profile=qos_profile_sensor_data)
        self.data = None
        self.timer = self.create_timer(1 , self.update_data)
        self.plotter = self.create_timer(1, self.handle_plot)
        # self.turner = self.create_timer(5, self.turn)



        #############
        # data
        #############

        self.ranges = None
        self.angle_min = None
        self.angle_increment = None

        ##################
        # position
        ##################

        self.curr_x = 0
        self.curr_y = 0
        self.dir = 0

        ##################
        # grid og visual
        #################   

        self.fig, self.ax = plt.subplots()


        self.spots = {}

        # hvor stor skal vores måleområde være
        self.data_range_min = -50 #cm
        self.data_range_max = 50

        # precision +- for lidar. Så hvor langt ud fra hvert punkt fitter vi
        self.precision = 1 #cm

        # hvor meget mellemrum mellem hver punkt i grid
        self.grid = 1 # cm
        self.grid_multiplier = 10

        # Vi laver punkterne til gridden
        self.punkter_x = []
        self.punkter_y = []
        # hvor præcis skal punkterne på den grønne grid være
        self.diviser = 20
        for y in range(self.data_range_min,self.data_range_max,self.grid):
            for x in range(self.data_range_min,self.data_range_max,self.grid):
                self.punkter_x.append(x/self.diviser)
                self.punkter_y.append(y/self.diviser)

       

        self.x_original = []
        self.y_original = []
        self.x_final = []
        self.y_final = []




    # omregner polarkoordinat til koordinat
    def polar_til_punkt(self, afstand, vinkel_radianer):
        if afstand == None or afstand > 1:
            return 0,0
        punktx = math.cos(vinkel_radianer)*afstand
        punkty = math.sin(vinkel_radianer)*afstand

        return punktx, punkty

      # fjerner alle de ekstra punkter der er fittet til gridden. 
    def remove_extra_data(self, x_fitted, y_fitted):
        # Sætter alle punkter ind i dict dvs fjerne dupes
        for i in range(len(x_fitted)):
            x = x_fitted[i]
            y = y_fitted[i]
            self.spots[(x, y)] = 1
            

    def behandl_data(self, ranges, angle_min, angle_increment):
        x_test = []
        y_test = []

        # alle punkter omskrives til koordinater og fittes til nærmneste 10'endedel
        for i in range(len(ranges)):
            x, y = self.polar_til_punkt(ranges[i], angle_min+i*angle_increment+self.dir)
            x_test.append(x)
            y_test.append(y)
            
            x_test_fit = [round(x,2) for x in x_test]
            y_test_fit = [round(x,2) for x in y_test]



        # Fjerner de ekstra datapunkter og koncentrerer dem til de røde prikker
        self.remove_extra_data(x_test_fit, y_test_fit)

        # retunerer de røde punkter og startpunkterne
        x_test_final = [key[0] for key in self.spots.keys()]
        y_test_final = [key[1] for key in self.spots.keys()]

        # print(x_test_final)
        return x_test, y_test, x_test_final, y_test_final

    def update_data(self):
        if self.ranges:
            print("UPDATE")
            self.x_original, self.y_original, self.x_final, self.y_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)


    def listener_callback(self, msg):
        print("Fetching new data")
        self.ranges = msg.ranges
        self.angle_min = msg.angle_increment
        self.angle_increment = msg.angle_increment

    def plot_grid(self):
        # grid
        self.graph = self.ax.plot(self.punkter_x, self.punkter_y, 'o', markersize = 1, color = "green")[0]
        self.graph1 = self.ax.plot(self.x_original, self.y_original,'o', markersize = 2, color = "blue")[0]
        self.graph2 = self.ax.plot(self.x_final,self.y_final, 'o', markersize = 2, color = "red")[0]

    def move_once(self):
        val = round(self.grid/self.grid_multiplier,1)

        if ((round(self.curr_x-(val),1), self.curr_y) not in self.spots): # left
            print("left", self.curr_x, self.curr_y)
            self.curr_x -= val
        elif ((self.curr_x, round(self.curr_y+(val),1)) not in self.spots): # up
            print("up", self.curr_x, self.curr_y)
            self.curr_y += val
        elif ((round(self.curr_x + val,1), self.curr_y) not in self.spots): # right
            print("right", self.curr_x, self.curr_y)
            self.curr_x += val
        elif ((self.curr_x, round(self.curr_y-val,1)) not in self.spots): # down
            print("down", self.curr_x, self.curr_y)
            self.curr_y -= val
        else:
            print("FANGET")
        self.curr_x = round(self.curr_x,1)
        self.curr_y = round(self.curr_y,1)

        self.x_final.append(self.curr_x)
        self.y_final.append(self.curr_y)

        self.spots[self.curr_x, self.curr_y] = 1

    

    def show_grid(self):
        

        print("Plotting1")
        self.x_original, self.y_original, self.x_final, self.y_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)
        self.fig, self.ax = plt.subplots()
        # self.graph = self.ax.plot(self.punkter_x, self.punkter_y, 'o', markersize = 1, color = "green")[0]
        # self.graph1 = self.ax.plot(self.x_original, self.y_original,'o', markersize = 2, color = "blue")[0]
        self.graph2 = self.ax.plot(self.x_final,self.y_final, 'o', markersize = 2, color = "red")[0]
        plt.show()

        print("SHOW")

    def handle_plot(self):
        if self.ranges:
            # self.behandl_data(self.ranges, self.angle_min, self.angle_increment)
            self.show_grid()

def main():
    t = turtlebot()
    rclpy.spin(t)

main()