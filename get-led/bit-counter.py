import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

def dec2bin(value):
    return [int(element) for element in bin(value)[2:].zfill(8)]


leds = [16, 12, 25, 17, 27, 23, 22, 24]
GPIO.setup(leds, GPIO.OUT)

GPIO.output(leds, 0)

sleep_time = 0.2
up = 9
down = 10

GPIO.setup(up, GPIO.IN)
GPIO.setup(down, GPIO.IN)

num = 0

while True:
    if GPIO.input(up):
        num+=1
        print(num, dec2bin(num))
        time.sleep(0.2)
    if GPIO.input(down) and num > 0:
        num-=1
        print(num, dec2bin(num))
        time.sleep(0.2)
    if num > 127:
        num = 0
    GPIO.output(leds, dec2bin(num))