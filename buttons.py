# Imports
from machine import Pin
import time

# Set up our button names and GPIO pin numbers
# Also set pins as inputs and use pull downs
buttonLeft = Pin(3, Pin.IN, Pin.PULL_DOWN)
buttonRight = Pin(13, Pin.IN, Pin.PULL_DOWN)

# Set up our LED names and GPIO pin numbers
amber = Pin(20, Pin.OUT)
green = Pin(19, Pin.OUT)
red = Pin(18, Pin.OUT)

amberStatus = 0
greenStatus = 0
redStatus = 0
while True: # Loop forever
    
    time.sleep(0.2) # Short Delay
    
    if buttonLeft.value() == 1 and buttonRight.value() == 1:
        greenStatus = 1 - greenStatus
        green.value(greenStatus)
        print("green status", greenStatus)
        continue
    
    if buttonLeft.value() == 1:
        redStatus = 1 - redStatus  # flips 0 -> 1 and 1 -> 0
        red.value(redStatus)
        print("red status", redStatus)
        
    if buttonRight.value() == 1:
        amberStatus = 1 - amberStatus
        amber.value(amberStatus)
        print("amber status", amberStatus)
