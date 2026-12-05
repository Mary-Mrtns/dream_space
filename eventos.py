#eventos.py - explorar um local: recursos, fragmentos de memória e eventos aleatórios.
import random

import config
import galaxia
import historia


def sortear_evento(planeta):
    # R8: devolve o nome de um evento aleatório ou None.
    if planeta["tipo"] == "Tempestuoso":
        return "tempestade"                       # sempre ativo aqui
    if planeta["tipo"] in ("Nave", "Kepler"):
        return None
    if random.random() >= config.CHANCE_EVENTO:
        return None
    # em planetas de gelo, tempestades são mais comuns
    pesos = [3, 1, 1] if planeta["tipo"] in ("Gelado", "Lua de gelo") else [1, 1, 1]
    return random.choices(config.EVENTOS, weights=pesos)[0]


def aplicar_evento(estado, evento):
    # Aplica o efeito do evento e devolve a mensagem.
    if evento == "tempestade":
        estado["oxigenio"] = max(0, estado["oxigenio"] - 10)
        return "Tempestade! Você perdeu 10 de oxigênio."
    if evento == "pane":
        estado["combustivel"] = max(0, estado["combustivel"] - 10)
        return "Pane no propulsor! Você perdeu 10 de combustível."
    estado["inventario"]["sucata"] += 2
    return "Achado raro! Você encontrou 2 sucatas extras."


def explorar(estado):
    # R3/R4/R7/R8: explora o local atual.

    # Devolve (mensagens, fragmento). `fragmento` é None se nada foi lembrado.
    planeta = galaxia.planeta_atual(estado)
    if not galaxia.pode_explorar(estado):
        return ["Não há mais nada para encontrar aqui."], None

    custo = config.CUSTO_EXPLORAR.get(planeta["tipo"], config.CUSTO_EXPLORAR_PADRAO)
    estado["oxigenio"] = max(0, estado["oxigenio"] - custo)
    planeta["explorado"] += 1
    estado["turnos"] += 1
    mensagens = [f"Você explorou {planeta['nome']} e gastou {custo} de oxigênio."]

    # recursos do planeta (quantidade sorteada dentro de um intervalo)
    for recurso, (minimo, maximo) in config.RECURSOS_POR_TIPO[planeta["tipo"]].items():
        quantidade = random.randint(minimo, maximo)
        estado["inventario"][recurso] += quantidade
        mensagens.append(f"+{quantidade} {recurso}")

    # fragmento de memória: na nave (3x) ou na 1ª exploração de um local da história
    fragmento = None
    if planeta["tipo"] == "Nave" or (planeta["historia"] is not None and planeta["explorado"] == 1):
        fragmento = historia.recuperar_fragmento(estado, mensagens)

    evento = sortear_evento(planeta)
    if evento is not None:
        mensagens.append(aplicar_evento(estado, evento))
    return mensagens, fragmento
