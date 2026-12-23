# ui.py - tudo que o jogador VÊ: menus, telas e cores (só imprime, não decide nada).
import textwrap

from colorama import Fore, Style, init

import config
import utils

init(autoreset=True)     # a cor volta ao normal sozinha depois de cada print
LARGURA = 60


# utilidades
def cabecalho(titulo, cor=Fore.CYAN):
    # Mostra um título centralizado entre duas linhas.
    print(cor + Style.BRIGHT + "=" * LARGURA)
    print(cor + Style.BRIGHT + titulo.center(LARGURA))
    print(cor + Style.BRIGHT + "=" * LARGURA)


def barra(valor, maximo=100, tamanho=10):
    # Desenha uma barra de progresso, ex.: [██████░░░░].
    cheios = round(valor / maximo * tamanho)
    return "█" * cheios + "░" * (tamanho - cheios)


def cor_do_valor(valor):
    # Vermelho se estiver baixo, amarelo no meio, verde se estiver bom.
    if valor < 30:
        return Fore.RED
    if valor < 60:
        return Fore.YELLOW
    return Fore.GREEN


def mostrar_mensagens(mensagens, cor=Fore.CYAN):
    # Imprime uma lista de mensagens.
    for mensagem in mensagens:
        print(cor + f"  {mensagem}")


def msg_alerta(texto):
    # Imprime um aviso em vermelho.
    print(Fore.RED + texto)


# menu inicial
def mostrar_menu_inicial():
    cabecalho("D R E A M   S P A C E", Fore.MAGENTA)
    print("  1 - Novo jogo")
    print("  2 - Carregar")
    print("  3 - Ranking")
    print("  4 - Sair")


def mostrar_ranking(registros):
    # Mostra o top do ranking. `registros` é uma lista de dicionários.
    cabecalho("RANKING - MELHORES NAVEGADORES", Fore.YELLOW)
    if not registros:
        print("  Nenhum registro ainda. Seja o primeiro!")
    for posicao, registro in enumerate(registros, start=1):
        print(f"  {posicao:>2}. {registro['nome'].ljust(16)} "
              f"{registro['pontuacao'].rjust(6)} pts   {registro['data']}")


# tela do jogo
ROTULOS_MELHORIAS = {"tanque_combustivel": "Tq. comb.", "tanque_oxigenio": "Tq. oxig.", "propulsor": "Propulsor"}

def mostrar_status(estado, local, porcentagem, lembrados, total, capacidades):
    # Tela principal com os recursos do jogador.
    inv = estado["inventario"]
    print(Fore.CYAN + "=" * LARGURA)
    print(Fore.CYAN + Style.BRIGHT + f" DREAM SPACE | Local: {local['nome']} ({local['tipo']})")
    print(Fore.CYAN + "=" * LARGURA)
    cap_combustivel, cap_oxigenio = capacidades          # desempacota a tupla
    for rotulo, valor, cap in (("Combustível", estado["combustivel"], cap_combustivel),
                               ("Oxigênio   ", estado["oxigenio"], cap_oxigenio)):
        print(f" {rotulo} {cor_do_valor(valor * 100 // cap)}[{barra(valor, cap)}] {valor}/{cap}")
    print(f" Memória     {Fore.MAGENTA}[{barra(porcentagem)}] {porcentagem}% ({lembrados}/{total})")
    scanner = "sim" if estado["scanner"] else "não"
    print(f" Cristais: {inv['cristal']} | Gelo: {inv['gelo']} | Sucata: {inv['sucata']} | Scanner: {scanner}")
    niveis = " | ".join(f"{ROTULOS_MELHORIAS[chave]} {estado['melhorias'][chave]}/{len(custos)}"
                        for chave, (_, custos) in config.MELHORIAS.items())
    print(f" Melhorias: {niveis}")
    print("-" * LARGURA)


def mostrar_menu_jogo():
    print("  1 - Saltar     2 - Explorar   3 - Converter")
    print("  4 - Diário     5 - Salvar     6 - Sair")


def mostrar_destinos(destinos, combustivel):
    # Lista os destinos: [(indice, nome, custo, descricao), ...].
    print(Fore.CYAN + f"DESTINOS (combustível: {combustivel})")
    for numero, (_, nome, custo, descricao) in enumerate(destinos, start=1):
        cor = Fore.GREEN if custo <= combustivel else Fore.RED
        print(f"  {numero} - {nome.ljust(10)} custo {cor}{str(custo).rjust(2)}{Style.RESET_ALL}  {descricao}")
    print("  0 - Voltar")


def mostrar_oficina(estado):
    inv = estado["inventario"]
    print(Fore.CYAN + "OFICINA DA NAVE")
    print(f"  Cristais: {inv['cristal']} | Gelo: {inv['gelo']} | Sucata: {inv['sucata']}")
    print("  1 - Cristal -> +15 combustível")
    print("  2 - Gelo    -> +15 oxigênio")
    print(f"  3 - Instalar scanner ({config.CUSTO_SCANNER} sucatas)")
    for numero, (chave, (nome, custos)) in enumerate(config.MELHORIAS.items(), start=4):
        nivel = estado["melhorias"][chave]
        preco = f"{custos[nivel]} sucatas" if nivel < len(custos) else "nível máximo"
        print(f"  {numero} - {nome} (nível {nivel}/{len(custos)}): {preco}")
    print("  0 - Voltar")


def mostrar_fragmento(fragmento, total):
    # Mostra um fragmento de memória, com o texto quebrado em linhas.
    utils.limpar_tela()
    cabecalho(f"MEMÓRIA {fragmento['id']}/{total} - {fragmento['titulo'].upper()}", Fore.MAGENTA)
    print()
    print(textwrap.fill(fragmento["texto"], width=LARGURA - 4,
                        initial_indent="  ", subsequent_indent="  "))
    print()
    utils.pausa()


def mostrar_diario(linhas):
    cabecalho("DIÁRIO DE BORDO")
    if not linhas:
        print("  O diário está vazio.")
    for linha in linhas[-15:]:                      # só as 15 últimas entradas
        print(textwrap.fill(linha, width=LARGURA, subsequent_indent="    "))


def mostrar_final(venceu, pontos, estado):
    utils.limpar_tela()
    cor = Fore.GREEN if venceu else Fore.RED
    cabecalho("VOCÊ LEMBROU DE TUDO" if venceu else "FIM DE JOGO", cor)
    if venceu:
        print(f"  {estado['nome']} chegou a Kepler. A humanidade começa de novo.")
    elif estado["oxigenio"] <= 0:
        print("  O oxigênio acabou. A viagem termina no silêncio do espaço.")
    else:
        print("  Sem combustível, a nave ficou à deriva para sempre.")
    print(f"\n  Pontuação final: {Fore.YELLOW}{pontos} pontos")
    print(f"  Turnos: {estado['turnos']}")
    print()
