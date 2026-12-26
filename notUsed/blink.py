from gpiozero import LED
import time


led = LED(17)

led.on()

test = False

while(True):
    if test:
        led.on()
        test = False
    else:
        led.off()
        test = True
    time.sleep(2)       

