from machine import Pin
from time import sleep_ms

led_13 = Pin(13, Pin.OUT)

def main():
    led_13.value(1)
    sleep_ms(1000)
    led_13.value(0)

if __name__ == '__main__':
    main()
