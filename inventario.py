# inventario.py - recursos coletados: converter em combustível/oxigênio e scanner.
import config
import nave

def converter(estado, recurso, quantidade=1):
    #R5: troca cristal por combustível ou gelo por oxigênio.

    # `quantidade` tem valor padrão 1. Devolve (deu_certo, mensagem).
    destinos = {"cristal": "combustivel", "gelo": "oxigenio"}
    if recurso not in destinos:
        return False, "Esse recurso não pode ser convertido."
    if estado["inventario"][recurso] < quantidade:
        return False, f"Você não tem {recurso} suficiente."
    alvo = destinos[recurso]
    limite = nave.capacidade(estado, alvo)         # os tanques melhorados guardam mais
    if estado[alvo] >= limite:
        return False, "O tanque já está cheio."

    estado["inventario"][recurso] -= quantidade
    estado[alvo] = min(limite, estado[alvo] + config.GANHO_CONVERSAO * quantidade)
    nome = {"combustivel": "Combustível", "oxigenio": "Oxigênio"}[alvo]
    return True, f"Convertido! {nome} agora: {estado[alvo]}/{limite}."


def instalar_scanner(estado):
    # R9: gasta sucatas para instalar o scanner. Devolve (deu_certo, mensagem).
    if estado["scanner"]:
        return False, "O scanner já está instalado."
    if estado["inventario"]["sucata"] < config.CUSTO_SCANNER:
        return False, f"Você precisa de {config.CUSTO_SCANNER} sucatas."
    estado["inventario"]["sucata"] -= config.CUSTO_SCANNER
    estado["scanner"] = True
    return True, "Scanner instalado! Agora você vê os recursos dos planetas."

def melhorar(estado, chave):
    # R12: compra o próximo nível de uma melhoria da nave, pagando com sucatas.
    # `chave` é uma das chaves de config.MELHORIAS. Devolve (deu_certo, mensagem).
    nome, custos = config.MELHORIAS[chave]          # desempacota a tupla (nome, custos)
    nivel = estado["melhorias"][chave]
    if nivel >= len(custos):
        return False, f"{nome} já está no nível máximo."
    custo = custos[nivel]
    if estado["inventario"]["sucata"] < custo:
        return False, f"Você precisa de {custo} sucatas."

    estado["inventario"]["sucata"] -= custo
    estado["melhorias"][chave] = nivel + 1
    if chave in config.TANQUES:                     # o tanque novo já vem abastecido
        estado[config.TANQUES[chave]] += config.BONUS_TANQUE
        return True, f"{nome} nível {nivel + 1}! Capacidade +{config.BONUS_TANQUE} e já abastecido."
    return True, f"{nome} melhorado para o nível {nivel + 1}!"