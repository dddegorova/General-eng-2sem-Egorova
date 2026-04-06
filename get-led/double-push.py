import RPi.GPIO as GG
import time
GG.setmode(GG.BCM)
leds = [16, 12, 25, 17, 27, 23, 22, 24]
GG.setup(leds, GG.OUT)
GG.output(leds, 0)

up = 9
GG.setup(up, GG.IN)
down = 10
GG.setup(down, GG.IN)


num = 0
def dec2bin(value):
    return [int(element) for element in bin(value)[2:].zfill(8)]

while True:
    if GG.input(up) and not GG.input(down):
        num+=1
        if num < 0 or num > 255:
            num = 0
        print(num, dec2bin(num))
        time.sleep(0.2)
    elif GG.input(down) and not GG.input(up):
        num -=1
        if num < 0 or num > 255:
            num = 0
        print(num, dec2bin(num))
        time.sleep(0.2)
    elif GG.input(down) and GG.input(up):
        num = 255
        print(num, dec2bin(num))
    GG.output(leds, dec2bin(num))
