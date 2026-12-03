import os
import time

import serial


def abrir_porta():
    return serial.Serial(os.environ.get("PORTA_SENSOR", "COM3"), 115200, timeout=1)


def ler(porta):
    return porta.readline().decode().strip()


def main():
    porta = abrir_porta()
    while True:
        valor = ler(porta)
        print(valor)
        if valor == "fim":
            break
        time.sleep(0.01)


if __name__ == "__main__":
    main()
