# save_system.py - salvar e carregar o jogo com pickle.

# Por que pickle e não JSON? O JSON é texto: qualquer pessoa abre o arquivo e
# muda o combustível na mão. O pickle é binário, então não dá para editar no
# bloco de notas. E ele guarda as tuplas como tuplas (a posição dos planetas).

import os
import pickle

import config


def salvar(estado):
    # Grava o estado em dados/save.pkl. Devolve True se deu certo.
    try:
        os.makedirs(config.PASTA, exist_ok=True)
        with open(config.ARQ_SAVE, "wb") as arquivo:      # 'wb' = escrever binário
            pickle.dump(estado, arquivo)
        return True
    except (OSError, pickle.PicklingError):
        return False


def existe_save():
    # True se já existe um jogo salvo.
    return os.path.exists(config.ARQ_SAVE)


def carregar():
    # Lê o jogo salvo. Devolve o estado, ou None se não houver save válido.
    try:
        with open(config.ARQ_SAVE, "rb") as arquivo:      # 'rb' = ler binário
            estado = pickle.load(arquivo)
    except (OSError, pickle.UnpicklingError, EOFError, AttributeError, ImportError, IndexError):
        return None

    # confere se é mesmo um save do Dream Space
    if not isinstance(estado, dict):
        return None
    for chave in config.CHAVES_DO_ESTADO:
        if chave not in estado:
            return None

    # saves de versões antigas não têm as melhorias: completa com nível 0
    melhorias = estado.setdefault("melhorias", {})
    for chave in config.MELHORIAS:
        melhorias.setdefault(chave, 0)
    return estado