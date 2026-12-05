# placar.py - ranking em CSV (nome, pontuação, data).
import csv
import os
from datetime import datetime

import config

CAMPOS = ["nome", "pontuacao", "data"]


def registrar(nome, pontuacao):
    # Adiciona uma linha no ranking.csv. Devolve True se deu certo.
    try:
        os.makedirs(config.PASTA, exist_ok=True)
        novo = not os.path.exists(config.ARQ_RANKING)
        with open(config.ARQ_RANKING, "a", newline="", encoding="utf-8") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
            if novo:
                escritor.writeheader()
            escritor.writerow({"nome": nome, "pontuacao": pontuacao,
                               "data": datetime.now().strftime("%d/%m/%Y")})
        return True
    except OSError:
        return False


def ler_top(limite=10):
    # Devolve os melhores registros (lista de dicionários), do maior para o menor.
    try:
        with open(config.ARQ_RANKING, "r", newline="", encoding="utf-8") as arquivo:
            registros = [linha for linha in csv.DictReader(arquivo)
                         if linha["pontuacao"].isdigit()]
    except (FileNotFoundError, KeyError):
        return []
    # tudo volta do CSV como string, então convertemos para int na hora de ordenar
    registros.sort(key=lambda r: int(r["pontuacao"]), reverse=True)
    return registros[:limite]
