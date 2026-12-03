# exemplo-sensor

Lê pela porta serial os valores enviados por um sensor do laboratório e mostra cada leitura na tela até receber a
palavra `fim`. Repositório de demonstração da verificação automática do LARA.

| | |
|---|---|
| **Responsável** | Equipe do TCC de Engenharia de Software |
| **Situação** | ativo |

## Como instalar

```bash
pip install -r requirements.txt
```

## Como rodar

```bash
python leitura.py
```

Para outra porta: defina `PORTA_SENSOR` (ex.: `PORTA_SENSOR=/dev/ttyUSB0` no Linux).

## Estrutura

| Arquivo | O que tem |
|---|---|
| `leitura.py` | leitura da serial |

## Hardware e interfaces

| Item | Detalhe |
|---|---|
| Conexão | serial USB, 115200 baud |
| Porta padrão | `COM3` (Windows) |
