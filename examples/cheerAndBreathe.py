import time

import plasma
import urequests
from ezwifi import connect
from machine import Pin

URL = "http://api.thingspeak.com/channels/1417/field/2/last.json"
UPDATE_INTERVAL = 120  # refresh interval in secs. Be nice to free APIs!

# Set how many LEDs you have
NUM_LEDS = 50

# Set the brightness
BRIGHTNESS = 0.5


# Print out WiFi connection messages for debugging
def wifi_message(_wifi, message):
    print(message)


def wifi_failed(message=""):
    print(f"Wifi connection failed! {message}")
    # flash the onboard LED after getting data
    pico_led.value(True)
    time.sleep(0.2)
    pico_led.value(False)


def hex_to_rgb(hex):
    # converts a hex colour code into RGB
    h = hex.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return r, g, b


def float_range(start, stop, step):
    while start < stop:
        yield start
        start += step


# set up the Pico W's onboard LED
pico_led = Pin("LED", Pin.OUT)

# set up the WS2812 / NeoPixel™ LEDs
led_strip = plasma.WS2812(NUM_LEDS, color_order=plasma.COLOR_ORDER_RGB)

# start updating the LED strip
led_strip.start()

# set up wifi
try:
    connect(
        failed=wifi_failed, info=wifi_message, warning=wifi_message, error=wifi_message
    )
except ValueError as e:
    wifi_failed(e)

while True:
    # open the json file
    print(f"Requesting URL: {URL}")
    r = urequests.get(URL)
    # open the json data
    j = r.json()
    print("Data obtained!")
    r.close()

    # flash the onboard LED after getting data
    pico_led.value(True)
    time.sleep(0.2)
    pico_led.value(False)

    # extract hex colour from the data
    hex = j["field2"]

    # and convert it to RGB
    r, g, b = hex_to_rgb(hex)

    # adjust the brightness
    for br in range(0, (BRIGHTNESS * 10), 1):
        for led in range(NUM_LEDS):
            print(f"Brightness {br}, led {led}")
            ir, ig, ib = (int(i * (br / 10)) for i in (r, g, b))
            led_strip.set_rgb(led, ir, ig, ib)
    time.sleep(5)

    for br in range((BRIGHTNESS * 10), 0 - 1):
        for led in range(NUM_LEDS):
            print(f"Brightness {br}, led {led}")
            r, g, b = (int(i * (br / 10)) for i in (r, g, b))
            led_strip.set_rgb(led, ir, ig, ib)
        time.sleep(0.5)
    time.sleep(20)
