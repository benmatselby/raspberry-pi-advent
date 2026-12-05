from machine import Pin
import time

red = Pin(18, Pin.OUT)
amber = Pin(19, Pin.OUT)
green = Pin(20, Pin.OUT)
leds = (red, amber, green)

merryChristmas = [
    (red, 1.0, "We"),
    (amber, 1.0, " wish"),
    (green, 0.5, " you"),
    (red, 0.5, " a"),
    (amber, 1.0, " mer-"),
    (green, 1.0, "ry"),
    (red, 1.0, " Christ-"),
    (amber, 2.0, "mas!\n"),
    (green, 1.0, "We"),
    (red, 1.0, " wish"),
    (amber, 0.5, " you"),
    (green, 0.5, " a"),
    (red, 1.0, " mer-"),
    (amber, 1.0, "ry"),
    (green, 1.0, " Christ-"),
    (red, 2.0, "mas!\n"),
    (amber, 1.0, "We"),
    (green, 1.0, " wish"),
    (red, 1.0, " you"),
    (amber, 1.0, " a"),
    (green, 1.0, " mer-"),
    (red, 1.0, "ry"),
    (amber, 1.0, " Christ-"),
    (green, 2.0, "mas\n"),
    (red, 1.0, "And"),
    (amber, 1.0, " a"),
    (green, 1.0, " hap-"),
    (red, 2.0, "py"),
    (amber, 1.0, " New"),
    (leds, 3.0, " Year!\n\n"),
]

ocarinaOfTime = [
    (red, 2.0, "Baa-"),
    (amber, 1.0, " da"),
    (green, 3.0, " daaa...\n"),
    (amber, 0.5, "da-"),
    (green, 0.5, "da"),
    (red, 2.0, " Baa-"),
    (amber, 1.0, " da"),
    (green, 3.0, " daaa...\n"),
    (red, 2.0, "Baa-"),
    (amber, 1.0, " da"),
    (green, 2.0, " daaa-"),
    (amber, 1.0, " da"),
    (red, 3.0, " dooo...\n"),
    (green, 0.5, "da-"),
    (amber, 0.5, "da"),
    (red, 3.0, " daaa-"),
    (leds, 3.0, " --\n\n"),
]

twentiethCenturyFox = [
    (red, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (green, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (red, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (green, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (leds, 1.0, " DUM!\n"),
    (None, 0.5, ""),
    (green, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (red, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (green, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (red, 0.25, "dug-"),
    (amber, 0.25, "ga-"),
    (green, 0.75, " DUM!"),
    (leds, 1.25, " DUM!\n"),
    (None, 0.5, ""),
    (red, 1.0, "DAA,"),
    (amber, 0.33, " da-"),
    (green, 0.33, "da-"),
    (amber, 0.34, "da"),
    (red, 2.5, " DAA-\n"),
    (green, 0.33, "da-"),
    (amber, 0.33, "da-"),
    (red, 0.34, "da"),
    (green, 2.5, " DAA-\n"),
    (red, 0.33, "da-"),
    (amber, 0.33, "da-"),
    (green, 0.34, "da"),
    (red, 0.5, " DAA-"),
    (amber, 0.5, "DAA-"),
    (green, 0.5, "DAA-"),
    (leds, 3.5, "DAAAAAAAA!\n\n"),
]

sariasSong = [
    (red, 0.5, "Da-"),
    (amber, 0.5, "da-"),
    (green, 1.0, "DAA!\n"),
    (red, 0.5, "Da-"),
    (amber, 0.5, "da-"),
    (green, 1.0, "DAA!\n"),
    (red, 0.5, "Da-"),
    (amber, 0.5, "da-"),
    (green, 0.5, "da-"),
    (amber, 0.5, "da-"),
    (red, 1.0, "DOO,"),
    (green, 0.5, " da-"),
    (amber, 0.5, "da-"),
    (red, 0.5, "da-"),
    (amber, 0.5, "da-"),
    (green, 2.0, "DOOO-\n"),
    (None, 0.5, ""),
    (amber, 0.5, "da-"),
    (red, 0.5, "da-"),
    (leds, 2.0, "DOOO!\n\n"),
]

indianaJones = [
    (red, 0.25, "da-"),
    (amber, 0.75, "DAA"),
    (green, 0.25, " da-"),
    (amber, 0.75, "DAA,"),
    (red, 0.25, " da-"),
    (amber, 0.25, "da-"),
    (green, 3.0, "DAAA!\n"),
    (red, 0.25, "da-"),
    (amber, 0.25, "da-"),
    (green, 1.0, "DAA"),
    (amber, 0.25, " da-"),
    (red, 0.25, "da-"),
    (amber, 0.25, "da-"),
    (green, 0.25, "da-"),
    (red, 2.5, "DAAA!\n"),
    (green, 0.25, "da-"),
    (amber, 0.75, "DAA"),
    (red, 0.25, " da-"),
    (amber, 0.75, "DAA,"),
    (green, 0.25, " da-"),
    (amber, 0.25, "da-"),
    (red, 3.0, "DAAA!\n"),
    (amber, 0.25, "da-"),
    (green, 0.25, "da-"),
    (red, 1.0, "DAA"),
    (amber, 0.25, " da-"),
    (green, 1.25, "DAA"),
    (amber, 0.25, " da-"),
    (leds, 3.25, "DAAAA!\n\n"),
]

weWillRockYou = [
    # Bar 1: Stomp - Stomp - CLAP! (beats 1-2) | Stomp - Stomp - CLAP! (beats 3-4)
    (red, 0.5, "STOMP-"),
    (amber, 0.5, "STOMP-"),
    (leds, 1.0, "CLAP! "),
    (red, 0.5, "STOMP-"),
    (amber, 0.5, "STOMP-"),
    (leds, 1.0, "CLAP!\n"),
    # Bar 2: Stomp - Stomp - CLAP! (beats 1-2) | Stomp - Stomp - CLAP! (beats 3-4)
    (red, 0.5, "STOMP-"),
    (amber, 0.5, "STOMP-"),
    (leds, 1.0, "CLAP! "),
    (red, 0.5, "STOMP-"),
    (amber, 0.5, "STOMP-"),
    (leds, 1.0, "CLAP!\n"),
    # Bar 3-4: "We will, we will ROCK YOU!"
    (red, 0.5, "We"),
    (amber, 0.5, " will,"),
    (green, 1.0, " we"),
    (amber, 1.0, " will"),
    (red, 1.0, " ROCK"),
    (leds, 2.0, " YOU!\n"),
    (None, 2.0, ""),
    # Bar 5-6: "We will, we will ROCK YOU!"
    (red, 0.5, "We"),
    (amber, 0.5, " will,"),
    (green, 1.0, " we"),
    (amber, 1.0, " will"),
    (red, 1.0, " ROCK"),
    (leds, 2.0, " YOU!\n\n"),
    (None, 2.0, ""),
]

# pattern, bpm = merryChristmas, 120
# pattern, bpm = ocarinaOfTime, 108
# pattern, bpm = twentiethCenturyFox, 128
# pattern, bpm = sariasSong, 140
# pattern, bpm = indianaJones, 128
pattern, bpm = weWillRockYou, 84

beat = 60.0 / bpm


def all_off():
    for led in leds:
        led.value(0)


def pulse_led(target, duration):
    all_off()
    if target is None:
        time.sleep(duration)
        return

    targets = target if isinstance(target, (tuple, list)) else (target,)
    for led in targets:
        led.value(1)

    gap = min(0.025, duration * 0.12) if duration < 1.5 else 0.0
    if duration > gap > 0:
        time.sleep(duration - gap)
        all_off()
        time.sleep(gap)
    else:
        time.sleep(duration)


repeats = 3
for run in range(1, repeats + 1):
    print("--- Loop", run, "of", repeats, "---")
    for target, beats, lyric in pattern:
        if lyric:
            print(lyric, end="")
        pulse_led(target, beats * beat)

all_off()
