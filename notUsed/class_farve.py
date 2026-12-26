import smbus
import time

class RGB_sensor:
    def __init__(self):
        self.bus = smbus.SMBus(1)
        self.bus.write_byte_data(0x44, 0x01, 0x05) 
        time.sleep(1)


    def get_color_hexes(self):
        b_red_high = self.bus.read_byte_data(0x44, 0x0C) # red forklaret af christian P
        time.sleep(0.01)
        b_green_high = self.bus.read_byte_data(0x44, 0x0A) # green
        time.sleep(0.01)
        b_blue_high = self.bus.read_byte_data(0x44, 0x0E) # blue
        time.sleep(0.01)
        b_red_low = self.bus.read_byte_data(0x44, 0x0B)
        time.sleep(0.01)
        b_green_low = self.bus.read_byte_data(0x44, 0x09) 
        time.sleep(0.01)
        b_blue_low = self.bus.read_byte_data(0x44, 0x0D) 
        time.sleep(0.01)
        return [b_red_high, b_green_high, b_blue_high, b_red_low, b_green_low, b_blue_low]
    
    def interpret_colors(self):
        hexes = self.get_color_hexes()
        red = float(((hexes[0] << 8) + hexes[3])/65535) *255
        green = float(((hexes[1] << 8) + hexes[4])/65535) *255
        blue = float(((hexes[2] << 8) + hexes[5])/65535) *255

        color = ""

        if blue * 0.75 > green and blue * 0.75 > red and blue > 170:
            color = "red"
        
        return color
    
    def is_found(self):
        return self.interpret_colors == "red"
    
    