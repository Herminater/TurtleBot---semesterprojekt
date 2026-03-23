import smbus
import time

# Get I2C bus
bus = smbus.SMBus(1) # or smbus.SMBus(0)

# ISL29125 address, 0x44(68)
# Select configuation-1register, 0x01(01)
# 0x0D(13) Operation: RGB, Range: 360 lux, Res: 16 Bits
bus.write_byte_data(0x44, 0x01, 0x05)

time.sleep(1)

print("Reading colour values and displaying them in a new window\n")

def getAndUpdateColour():
    while True:
	# Read the data from the sensor
        # Insert code here

        # Convert the data to green, red and blue int values
        # Insert code here
        
        # Output data to the console RGB values
        # Uncomment the line below when you have read the red, green and blue values
        # print("RGB(%d %d %d)" % (red, green, blue))
        b_red_high = bus.read_byte_data(0x44, 0x0C) # red forklaret af christian P
        time.sleep(0.01) 

        b_green_high = bus.read_byte_data(0x44, 0x0A) # green
        time.sleep(0.01) 

        b_blue_high = bus.read_byte_data(0x44, 0x0E) # blue
        time.sleep(0.01) 
        
        b_red_low = bus.read_byte_data(0x44, 0x0B)
        time.sleep(0.01) 

        b_green_low = bus.read_byte_data(0x44, 0x09) 
        time.sleep(0.01) 

        b_blue_low = bus.read_byte_data(0x44, 0x0D) 
        time.sleep(0.01) 


        red = (float(((b_red_high << 8) + b_red_low)) / 65535) * 255
        blue = (float(((b_blue_high << 8) + b_blue_low)) / 65535) * 255
        green = (float(((b_green_high << 8) + b_green_low)) /65535) * 255


        if blue * 0.75 > green and blue * 0.75 > red and blue > 170:
            print("red")
        else:
            print("not red")
            

        print()
        print("Reading red: " , b_red_high, b_red_low, " Values ", red, " \n")
        print("Reading blue: " , b_blue_high, b_blue_low, " Value ", blue, " \n")
        print("Reading green: " , b_green_high, b_green_low, " Value ", green, " \n")


        time.sleep(1) 

getAndUpdateColour()