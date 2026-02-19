import threading
import time 

from measure_file import *
import class_farve
import class_map
import class_motor

# først laver vi flere tråde 

# en til motor
# en til afstand_sensor
# en til farve_sensor
turn_time = 1
angle = 360/10


turn_speed = ((2*math.PI)/(angle))/turn_time

map_X = 20
map_Y = 20

farve = class_farve.RGB_sensor()
map = class_map.Map(map_X, map_Y)
motor = class_motor.Motor()

dir = 0
start = 0
end = 0

while True:
    # tjek om vi har fundet det rigtige sted 
    if farve.is_found() and farve.is_found():
        motor.new_ang_vel(0)
        motor.new_lin_vel(0)
        break

    # mål afstand
    distance = measure()

    # opdater ny afstand + sæt op væg
    new_coords = map.calc_coords(distance, dir)
    map.insert_val(new_coords[0], new_coords[1])

    # opdater nuværende position:
    end = time.time()
    if (start != 0):
        elapsed = end-start
        dir += (180/math.PI)* (motor.curr_ang * elapsed)
        new_pos = map.calc_coords(motor.curr_lin*elapsed, dir)
        map.insert_visited(new_pos[0],new_pos[1])
        
    # ændrer retning og fart 
    if distance < 20:
        motor.new_ang_vel(0.0)
        motor.new_lin_vel(0.1)
    elif distance < 30:
        motor.new_lin_vel(0.0)
        motor.new_ang_vel(turn_speed)
    else:
        motor.new_ang_vel(0.0)
        motor.new_lin_vel(turn_speed)
    start = time.time()
    

    time.sleep(0.01)

    


