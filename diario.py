# diario.py - o diário de bordo (arquivo de texto).
from datetime import datetime

import config


def limpar():
    # Começa um diário novo (chamado no 'Novo jogo').
    try:
        with open(config.ARQ_DIARIO, "w", encoding="utf-8") as arquivo:
            arquivo.write("=== DIÁRIO DE BORDO - DREAM SPACE ===\n")
    except OSError:
        pass


def registrar(texto):
    # Acrescenta uma linha com data e hora no diário.
    try:
        with open(config.ARQ_DIARIO, "a", encoding="utf-8") as arquivo:
            agora = datetime.now().strftime("%d/%m/%Y %H:%M")
            arquivo.write(f"[{agora}] {texto}\n")
    except OSError:
        pass


def ler():
    # Devolve as linhas do diário (lista de strings).
    try:
        with open(config.ARQ_DIARIO, "r", encoding="utf-8") as arquivo:
            return [linha.rstrip("\n") for linha in arquivo]
    except FileNotFoundError:
        return []
