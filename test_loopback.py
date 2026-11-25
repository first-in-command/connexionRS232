import serial

ser = serial.Serial("COM1", 9600, bytesize=8, parity="N", stopbits=1, timeout=2)
ser.write(b"HELLO\n")
print("Reçu :", ser.readline())
ser.close()