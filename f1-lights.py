# Imports
from machine import Pin
import time
import random

# Set up our button names and GPIO pin numbers
# Also set pins as inputs and use pull downs
button = Pin(3, Pin.IN, Pin.PULL_DOWN)
buttonReset = Pin(13, Pin.IN, Pin.PULL_DOWN)

# Set up our LED names and GPIO pin numbers
amber = Pin(20, Pin.OUT)
green = Pin(19, Pin.OUT)
red = Pin(18, Pin.OUT)
lights = [amber, green, red]


def set_lights_off():
    """Turn all the lights off"""
    for light in lights:
        light.value(0)

# The main loop
while True:

    time.sleep(0.2) # Short Delay
    
    if button.value() == 1:
        for light in lights:
            light.value(1)
            time.sleep(1)
        
        wait = random.uniform(0.5,3)
        print("wait for", wait)
        time.sleep(wait)
        set_lights_off()
            
    if buttonReset.value() == 1:
        set_lights_off()
