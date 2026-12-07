# nave.py - o estado do jogador (a nave) e as regras de fim de jogo.
import config
import galaxia
import historia


def novo_estado(nome):
    # Monta o estado inicial do jogo (um único dicionário com tudo).
    return {
        "nome": nome,
        "combustivel": config.COMBUSTIVEL_INICIAL,
        "oxigenio": config.OXIGENIO_INICIAL,
        "inventario": {"cristal": 0, "gelo": 0, "sucata": 0},
        "scanner": False,
        "melhorias": {chave: 0 for chave in config.MELHORIAS},   # nível de cada melhoria
        "turnos": 0,
        "local": 0,                                    # índice em "planetas"
        "planetas": galaxia.criar_galaxia(),
        "fragmentos": historia.criar_fragmentos(),     # list comprehension, sempre lembrada=False
        "fim": None,                                   # None, "vitoria" ou "derrota"
    }

def capacidade(estado, recurso):
    # Capacidade máxima de "combustivel" ou "oxigenio", contando os tanques instalados.
    for chave, guardado in config.TANQUES.items():
        if guardado == recurso:
            return config.MAX_RECURSO + config.BONUS_TANQUE * estado["melhorias"][chave]

def capacidades(estado):
    # Devolve a tupla (capacidade de combustível, capacidade de oxigênio).
    return capacidade(estado, "combustivel"), capacidade(estado, "oxigenio")

def verificar_fim(estado):
    # R11: devolve "vitoria", "derrota" ou None.
    if historia.porcentagem_memoria(estado)[0] == 100:
        return "vitoria"
    if estado["oxigenio"] <= 0:
        return "derrota"

    # sem combustível para nenhum salto, sem cristais e sem nada para explorar
    destinos = galaxia.listar_destinos(estado)
    menor_custo = min([d[2] for d in destinos]) if destinos else 0
    sem_saida = estado["combustivel"] < menor_custo and estado["inventario"]["cristal"] == 0
    if sem_saida and not galaxia.pode_explorar(estado):
        return "derrota"
    return None


def calcular_pontuacao(estado, venceu):
    #Pontos que vão para o ranking (ver seção 3 do GDD).
    explorados = galaxia.contar_explorados(estado)
    if venceu:
        pontos = (1000 + estado["oxigenio"] + estado["combustivel"]
                  + 50 * explorados - 5 * estado["turnos"])
    else:
        lembrados = historia.porcentagem_memoria(estado)[1]
        pontos = 100 * lembrados + 20 * explorados
    return max(0, pontos)
