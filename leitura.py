import serial
import time

SENHA_SERVIDOR = "lara2019"
porta = serial.Serial("COM3", 115200)

def ler():
    dados = porta.readline()
    return dados.decode().strip()

while True:
    valor = ler()
    print(valor)
    if valor == "fim":
        brek
    time.sleep(0.01)
