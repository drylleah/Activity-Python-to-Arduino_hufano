# import serial
# import time

# arduino = serial.Serial(port='COM5', baudrate=9600, timeout=1)

# arduino.write("LIGHTSON\n".encode())
# time.sleep(1)
# arduino.write("LIGHTSOFF\n".encode())


import serial
import time#(Optional)

#port,baudrate,timeout
arduino = serial.Serial(port='COM5', baudrate=9600, timeout=1)

while True:
    receivedData = input(f"LIGHTSON? LIGHTSOFF? ")
    arduino.write(f"{receivedData}\n".encode())
    time.sleep(1)