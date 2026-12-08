# galaxia.py - o mapa: planetas, distâncias, destinos e os saltos.
import math
import random

import config


def nova_posicao(usadas):
    # Sorteia uma posição (x, y) de 0 a 9 que ainda não foi usada.

    # Devolve uma TUPLA, porque a posição de um planeta não muda.
    while True:
        posicao = (random.randint(0, 9), random.randint(0, 9))
        if posicao not in usadas:
            usadas.add(posicao)
            return posicao


def criar_galaxia():
    # Cria os 13 lugares do jogo: nave + 7 planetas comuns + 5 locais da história.
    usadas = {(5, 5)}
    galaxia = [{
        "nome": "Nave à deriva", "tipo": "Nave", "pos": (5, 5),
        "visivel": True, "explorado": 0, "historia": None,
    }]

    # R6: 7 planetas comuns, sempre visíveis.
    # 4 tipos são garantidos (gelo, cristal e sucata); os outros 3 são sorteados.
    tipos = ["Gelado", "Oceânico", "Vulcânico", "Rochoso"]
    tipos += [random.choice(config.TIPOS_COMUNS) for _ in range(7 - len(tipos))]
    random.shuffle(tipos)

    for nome, tipo in zip(random.sample(config.NOMES_COMUNS, 7), tipos):
        galaxia.append({
            "nome": nome, "tipo": tipo, "pos": nova_posicao(usadas),
            "visivel": True, "explorado": 0, "historia": None,
        })

    # R6: locais da história, ocultos até o fragmento anterior ser recuperado
    for fragmento, tipo, nome in config.HISTORIA:
        galaxia.append({
            "nome": nome, "tipo": tipo, "pos": nova_posicao(usadas),
            "visivel": False, "explorado": 0, "historia": fragmento,
        })
    return galaxia


def planeta_atual(estado):
    # Devolve o dicionário do lugar onde o jogador está.
    return estado["planetas"][estado["local"]]


def calcular_custo(origem, destino):
    # Combustível gasto no salto = distância entre as posições.
    return max(1, round(math.dist(origem["pos"], destino["pos"])))

def custo_do_salto(estado, destino):
    # Combustível do salto já com o desconto do propulsor eficiente.
    base = calcular_custo(planeta_atual(estado), destino)
    desconto = config.DESCONTO_COMBUSTIVEL * estado["melhorias"]["propulsor"]
    return max(1, round(base * (1 - desconto)))

def oxigenio_do_salto(estado):
    # Oxigênio do salto, reduzido pelo propulsor eficiente (nunca menos que 1).
    return max(1, config.CUSTO_SALTO_OXIGENIO - config.DESCONTO_OXIGENIO * estado["melhorias"]["propulsor"])

def descrever_recursos(tipo):
    # Texto com os recursos de um tipo de planeta (usado pelo scanner).
    recursos = config.RECURSOS_POR_TIPO[tipo]
    if not recursos:
        return "sem recursos"
    return ", ".join(recursos.keys())


def listar_destinos(estado):
    # Lista os destinos possíveis como tuplas (indice, nome, custo, descricao).
    destinos = []
    for indice, planeta in enumerate(estado["planetas"]):
        if indice == estado["local"] or planeta["tipo"] == "Nave" or not planeta["visivel"]:
            continue
        custo = custo_do_salto(estado, planeta)
        if estado["scanner"]:
            descricao = f"{planeta['tipo']} ({descrever_recursos(planeta['tipo'])})"
        else:
            descricao = "desconhecido"
        if planeta["historia"] is not None:
            descricao += "  * sinal da memória"
        destinos.append((indice, planeta["nome"], custo, descricao))
    return destinos


def saltar(estado, indice):
    # R2: salta para o planeta `indice`. Devolve (deu_certo, mensagens).
    destino = estado["planetas"][indice]
    custo = custo_do_salto(estado, destino)
    oxigenio = oxigenio_do_salto(estado)
    if estado["combustivel"] < custo:
        return False, [f"Combustível insuficiente: o salto custa {custo}."]

    estado["combustivel"] -= custo
    estado["oxigenio"] = max(0, estado["oxigenio"] - oxigenio)
    estado["local"] = indice
    estado["turnos"] += 1
    return True, [f"Salto concluído! Gastou {custo} de combustível e "
                  f"{oxigenio} de oxigênio. Você chegou em {destino['nome']}."]


def revelar_local(estado, numero_fragmento):
    #Torna visível o local da história que guarda esse fragmento. Devolve o nome ou None.
    for planeta in estado["planetas"]:
        if planeta["historia"] == numero_fragmento:
            planeta["visivel"] = True
            return planeta["nome"]
    return None


def limite_do_local(planeta):
    # Quantas vezes o local pode ser explorado (R4).
    return config.LIMITE_EXPLORACOES.get(planeta["tipo"], config.LIMITE_PADRAO)


def pode_explorar(estado):
    # True se ainda dá para explorar o local atual.
    planeta = planeta_atual(estado)
    return planeta["explorado"] < limite_do_local(planeta)


def contar_explorados(estado):
    # Quantos planetas (fora a nave) já foram explorados.
    return len([p for p in estado["planetas"]
                if p["explorado"] > 0 and p["tipo"] != "Nave"])
