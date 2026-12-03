"""Leitura contínua do sensor pela porta serial.

Mostra na tela cada linha que o sensor envia e para quando recebe ``fim``.
A porta vem da variável de ambiente ``PORTA_SENSOR`` (padrão ``COM3``)::

    PORTA_SENSOR=/dev/ttyUSB0 python leitura.py
"""

import os
import time

import serial

TAXA_BAUD = 115200


def abrir_porta():
    """Abre a porta serial do sensor.

    Returns:
        Objeto ``serial.Serial`` já aberto, com tempo limite de 1 s por leitura.

    Raises:
        serial.SerialException: Se a porta não existir ou estiver em uso.
    """
    # A velocidade precisa ser a mesma configurada no firmware do sensor.
    return serial.Serial(os.environ.get("PORTA_SENSOR", "COM3"), TAXA_BAUD, timeout=1)


def ler(porta):
    """Lê uma linha enviada pelo sensor.

    Args:
        porta: Porta serial aberta por ``abrir_porta``.

    Returns:
        Texto da linha, sem espaços nem quebra de linha nas pontas.
    """
    return porta.readline().decode().strip()


def main():
    """Lê e mostra os valores até o sensor enviar ``fim``."""
    porta = abrir_porta()
    while True:
        valor = ler(porta)
        print(valor)
        if valor == "fim":
            break
        # Pausa curta para não ocupar 100% da CPU enquanto espera o próximo valor.
        time.sleep(0.01)


if __name__ == "__main__":
    main()


def media(valores):
    """Calcula a média de uma lista de leituras.

    Args:
        valores: Leituras do sensor, em números.

    Returns:
        A média aritmética das leituras.
    """
    return sum(valores) / len(valores)
