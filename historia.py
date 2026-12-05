# historia.py - os 8 fragmentos de memória (a história do jogo).
import config
import galaxia


def criar_fragmentos():
    # Monta a lista de fragmentos a partir das tuplas de config.FRAGMENTOS.
    # O campo "lembrada" sempre começa False AQUI, no código: nenhum arquivo
    # externo consegue entregar memórias de graça.
    
    return [{"id": numero, "titulo": titulo, "texto": texto, "lembrada": False}
            for numero, titulo, texto in config.FRAGMENTOS]


def porcentagem_memoria(estado):
    # Devolve (porcentagem, lembrados, total) da memória do jogador.
    lembrados = [f for f in estado["fragmentos"] if f["lembrada"]]
    total = len(estado["fragmentos"])
    return len(lembrados) * 100 // total, len(lembrados), total


def recuperar_fragmento(estado, mensagens):
    # Marca o próximo fragmento como lembrado e revela o próximo local (R7).
    # Devolve o fragmento (dicionário) ou None se todos já foram lembrados.
    
    for fragmento in estado["fragmentos"]:
        if not fragmento["lembrada"]:
            fragmento["lembrada"] = True
            nome = galaxia.revelar_local(estado, fragmento["id"] + 1)
            if nome is not None:
                mensagens.append(f"Sinal detectado: {nome} apareceu no mapa!")
            return fragmento
    return None
