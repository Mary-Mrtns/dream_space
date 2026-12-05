# utils.py - funções de entrada e utilidades que qualquer módulo pode usar.
import os


def limpar_tela():
    # Limpa o terminal (cls no Windows, clear nos outros).
    os.system("cls" if os.name == "nt" else "clear")


def pausa(mensagem="Pressione Enter para continuar..."):
    # Espera o jogador apertar Enter.
    input(mensagem)


def pedir_int(mensagem="> ", minimo=1, maximo=9):
    # Pede um número inteiro entre minimo e maximo. Repete até ser válido.
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
            print(f"Digite um número de {minimo} a {maximo}.")
        except ValueError:
            print("Digite um número válido!")


def pedir_sim_nao(mensagem):
    # Pergunta (s/n). Devolve True para sim e False para não.
    while True:
        resposta = input(f"{mensagem} (s/n) > ").strip().lower()
        if resposta in ("s", "n"):
            return resposta == "s"
        print("Digite s ou n.")


def pedir_nome():
    # Pede o nome do astronauta (2 a 15 letras). Devolve o nome formatado.
    while True:
        nome = input("Nome do astronauta: ").strip().title()
        if 2 <= len(nome) <= 15 and nome.replace(" ", "").isalpha():
            return nome
        print("Use de 2 a 15 letras (sem números ou símbolos).")
