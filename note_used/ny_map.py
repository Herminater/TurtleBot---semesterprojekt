import matplotlib.pyplot as plt
import numpy as np
import math
import random
from matplotlib.animation import FuncAnimation
import time

"""
Robottens præcision er +-2 centimeter så vi behøver blot prikker hvert 4 cm.
Vi tager så modulo og sammeligner med hvad som er tættest på moduloen

Find spredning for at få precision ned

"""


class plotter:
    def __init__(self):
        self.spots = {}
        self.ranges = [0.4300000071525574, 0.4300000071525574, 0.42899999022483826, 0.4309999942779541, 0.4320000112056732, 0.43299999833106995, 0.4359999895095825, 0.43799999356269836, 0.4410000145435333, 0.4440000057220459, 0.44699999690055847, 0.45100000500679016, 0.45500001311302185, 0.460999995470047, 0.4650000035762787, 0.47099998593330383, 0.4779999852180481, 0.48399999737739563, None, 0.492000013589859, 0.5, 0.5090000033378601, 0.5180000066757202, 0.5289999842643738, None, None, 2.059999942779541, 2.0390000343322754, 6.203999996185303, 6.031000137329102, 1.684000015258789, 1.6540000438690186, 1.6790000200271606, 1.6480000019073486, 1.649999976158142, 1.656999945640564, 1.6820000410079956, 1.684000015258789, 4.084000110626221, 4.436999797821045, 4.895999908447266, 2.328000068664551, 2.2809998989105225, 2.257999897003174, 2.318000078201294, 4.622000217437744, 4.578000068664551, 3.937999963760376, 3.8010001182556152, None, 3.753999948501587, 3.7279999256134033, 3.7090001106262207, None, 4.380000114440918, 3.7279999256134033, 3.8010001182556152, 3.684000015258789, 4.382999897003174, 3.2950000762939453, None, 2.9140000343322754, 2.9140000343322754, None, 4.451000213623047, 6.048999786376953, 2.1619999408721924, None, 3.447000026702881, 3.684000015258789, 3.736999988555908, 3.492000102996826, 3.253000020980835, 3.049999952316284, 2.877000093460083, 2.7320001125335693, 2.5959999561309814, 2.4709999561309814, 2.365000009536743, 2.2690000534057617, 2.177999973297119, 2.0999999046325684, 2.0209999084472656, 1.9579999446868896, 1.8930000066757202, 1.8380000591278076, 1.7860000133514404, 1.7410000562667847, 1.6920000314712524, 1.6540000438690186, 1.6130000352859497, 1.5800000429153442, 1.5429999828338623, 1.5119999647140503, 1.4900000095367432, 1.4539999961853027, 1.434000015258789, 1.409000039100647, 1.3910000324249268, 1.3730000257492065, 1.3559999465942383, 1.340000033378601, 1.3300000429153442, 1.315999984741211, 1.3009999990463257, 1.2940000295639038, 1.284999966621399, 1.2710000276565552, 1.2660000324249268, 1.2630000114440918, 1.2519999742507935, 1.25, 1.2489999532699585, 1.25, 1.2389999628067017, 1.2380000352859497, 1.2430000305175781, 1.2450000047683716, 1.2430000305175781, None, 1.25, 1.2510000467300415, 1.2630000114440918, 1.2640000581741333, 1.2710000276565552, 1.2799999713897705, 1.2860000133514404, 1.2999999523162842, 1.3109999895095825, 1.3179999589920044, 1.3339999914169312, 1.3509999513626099, 1.371999979019165, 1.3890000581741333, 1.4079999923706055, 1.4279999732971191, 1.4520000219345093, 1.4739999771118164, 1.5119999647140503, 1.5360000133514404, 1.5759999752044678, 1.6139999628067017, 1.6540000438690186, 1.694000005722046, 1.7389999628067017, 1.7860000133514404, 1.8389999866485596, 1.8969999551773071, 1.9600000381469727, 2.002000093460083, None, 0.4779999852180481, 0.46799999475479126, 0.45899999141693115, 0.45100000500679016, 0.4429999887943268, 0.4339999854564667, 0.42800000309944153, 0.42100000381469727, 0.41499999165534973, 0.4099999964237213, 0.4050000011920929, 0.4000000059604645, 0.39500001072883606, 0.39100000262260437, 0.3880000114440918, 0.38499999046325684, 0.38199999928474426, 0.3790000081062317, 0.37700000405311584, 0.375, 0.37400001287460327, 0.3720000088214874, 0.3709999918937683, 0.3700000047683716, 0.36899998784065247, 0.36899998784065247, 0.36899998784065247, 0.36899998784065247, 0.3700000047683716, 0.4000000059604645, 0.3790000081062317, 0.3790000081062317, 0.3799999952316284, 0.382999986410141, 0.38499999046325684, 0.3880000114440918, 0.39100000262260437, 0.39500001072883606, 0.39899998903274536, None, 0.40400001406669617, 0.4090000092983246, 0.414000004529953, 0.42100000381469727, 0.4269999861717224, 0.4339999854564667, 0.44200000166893005, 0.44999998807907104, 0.45899999141693115, 0.47099998593330383, 0.47999998927116394, 0.49300000071525574, 0.5049999952316284, 0.5199999809265137, 0.5350000262260437, 0.5569999814033508, 0.5400000214576721, 0.5270000100135803, 0.5180000066757202, 0.5080000162124634, 0.5, 0.492000013589859, 0.48399999737739563, 0.47699999809265137, 0.47099998593330383, 0.4650000035762787, 0.460999995470047, 0.45500001311302185, 0.44999998807907104, 0.44600000977516174, 0.4440000057220459, 0.4399999976158142, 0.43700000643730164, 0.43299999833106995, 0.4309999942779541, 0.42899999022483826, 0.42800000309944153, 0.4269999861717224, 0.4269999861717224, 0.4269999861717224, None, 0.42500001192092896]
        self.angle_min = 0.005352807696908712
        self.angle_increment = 0.026953931897878647
        # self.ranges= None
        # self.angle_min = None
        # self.angle_increment = None
        self.curr_x = 0
        self.curr_y = 0
    
    # hvor stor skal vores måleområde være
        self.data_range_min = -50 #cm
        self.data_range_max = 50

    # precision +- for lidar. Så hvor langt ud fra hvert punkt fitter vi
        self.precision = 1 #cm

    # hvor meget mellemrum mellem hver punkt i grid
        self.grid = 1 # cm
        self.grid_multiplier = 10

        self.punkter_x = []
        self.punkter_y = []
        # hvor præcis skal punkterne på den grønne grid være
        self.diviser = 20
        for y in range(self.data_range_min,self.data_range_max,self.grid):
            for x in range(self.data_range_min,self.data_range_max,self.grid):
                self.punkter_x.append(x/self.diviser)
                self.punkter_y.append(y/self.diviser)
        
    # omregner polarkoordinat til koordinat
    def polar_til_punkt(self, afstand, vinkel_radianer):
        if afstand == None:
            return 0,0
        punktx = math.cos(vinkel_radianer)*afstand
        punkty = math.sin(vinkel_radianer)*afstand

        return punktx, punkty

    # fitter punkt til gridden. Så runder ned eller op til nærmest punkt. 
    def fit_punkt(punkt, grid):
        return round(punkt,1)

    # fjerner alle de ekstra punkter der er fittet til gridden. 
    def remove_extra_data_and_draw_lines(self, x_fitted, y_fitted):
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
            x, y = self.polar_til_punkt(ranges[i], angle_min+i*angle_increment)
            x_test.append(x)
            y_test.append(y)
            
            x_test_fit = [round(x,1) for x in x_test]
            y_test_fit = [round(x,1) for x in y_test]



        # Fjerner de ekstra datapunkter og koncentrerer dem til de røde prikker
        self.remove_extra_data_and_draw_lines(x_test_fit, y_test_fit)

        # retunerer de røde punkter og startpunkterne
        x_test_final = [key[0] for key in self.spots.keys()]
        y_test_final = [key[1] for key in self.spots.keys()]

        # print(x_test_final)
        return x_test, y_test, x_test_final, y_test_final

    def run_flere_plots(self):
        print("RUNNING")
        
        fig, ax = plt.subplots()

        x_test, y_test, x_test_final, y_test_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)
        # func_y = lambda  x : 2
        # func_x = lambda  y : -22
        # func_x2 = lambda  y : 22

        print("RUNNING")
        # x_hjem, y_hjem = self.lav_funktionsdata_y(func_y, -20,20)
        # x_hjem_2, y_hjem_2 = self.lav_funktionsdata_x(func_x, -20,20)
        # x_hjem_3, y_hjem_3 = self.lav_funktionsdata_x(func_x2, -5,5)

        # x_hjem += x_hjem_2 + x_hjem_3
        # y_hjem += y_hjem_2 + y_hjem_3

        empty_x = []
        empty_y=[]

        # lav 3 grader 
        graph = ax.plot(self.punkter_x, self.punkter_y, 'o', markersize = 1, color = "green")[0]
        graph1 = ax.plot(x_test, y_test,'o', markersize = 2, color = "blue")[0]
        graph2 = ax.plot(x_test_final,y_test_final, 'o', markersize = 2, color = "red")[0]
        # graph2 = ax.plot(empty_x, empty_y, 'o', markersize = 2, color = "red")[0]
        print("RUNNING")
        # graph3 = ax.plot(x_hjem,y_hjem, 'o', markersize = 2, color = "purple")[0]

        # self.remove_extra_data_and_draw_lines(x_hjem, y_hjem)

        # plt.plot(x_test, y_test, 's',markersize = 2, color = "blue")
        # plt.plot(x_test_final, y_test_final, 's', markersize = 2, color =  "red")
        # plt.plot(self.punkter_x, self.punkter_y, '.',markersize = 1, color = "green")


        def update(frame):
            
            hl, = plt.plot([],[])
            
            x_test, y_test, x_test_final, y_test_final = self.behandl_data(self.ranges, self.angle_min, self.angle_increment)

            # opdater data på graferne
            # graph1.set_xdata(x_test)
            # graph1.set_ydata(y_test)

            graph2.set_xdata(x_test_final)
            graph2.set_ydata(y_test_final)

            # graph2.set_xdata(empty_x)
            # graph2.set_ydata(empty_y)
            # print((0.3, -0.4) in self.spots)


            # evt append til en af listerne her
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


            x_test_final.append(self.curr_x)
            y_test_final.append(self.curr_y)

            self.spots[self.curr_x, self.curr_y] = 1

            # empty_x.append(self.curr_x)
            # empty_y.append(self.curr_y)



            # time.sleep(0.5)

        # animationsfunktion

    
        # self.find_best_path()
        print("RUNNING")
    
        
    def lav_funktionsdata_y(self, func_y, x_min, x_max):
        x_coords = []
        y_coords = []

        for x in range(x_min, x_max):
            x_coords.append(x/self.diviser)
            y_coords.append(func_y(x)/self.diviser)

        return x_coords, y_coords
    
    def lav_funktionsdata_x(self, func_x, y_min, y_max):
        x_coords = []
        y_coords = []

        for y in range(y_min, y_max):
            y_coords.append(y/self.diviser)
            x_coords.append(func_x(y)/self.diviser)

        return x_coords, y_coords


# p = plotter()

# p.run_flere_plots()



hl, = plt.plot([],[])

def update_line(hl, new_x):
    hl.set_xdata(np.append(hl.get_xdata(), new_x))
    hl.set_ydata(np.append(hl.get_ydata(), new_x))
    plt.draw()

update_line(hl, [5])

plt.show()