"""
Demonstrate the use of buttons on Plasma 2040 and Plasma 2350 W
"""

import time

from pimoroni import RGBLED, Button

user_sw = Button("USER_SW", repeat_time=0)
button_a = Button("BUTTON_A", repeat_time=0)

try:
    # Button B is only available on Plasma 2040
    button_b = Button("BUTTON_B", repeat_time=0)
except ValueError:
    button_b = None

led = RGBLED("LED_R", "LED_G", "LED_B")

led.set_rgb(255, 255, 255)

while True:
    if user_sw.read():
        print(f"Pressed User SW - {time.ticks_ms()}")
        led.set_rgb(255, 0, 0)

    if button_a.read():
        print(f"Pressed A - {time.ticks_ms()}")
        led.set_rgb(0, 255, 0)

    if button_b and button_b.read():
        print(f"Pressed B - {time.ticks_ms()}")
        led.set_rgb(0, 0, 255)
