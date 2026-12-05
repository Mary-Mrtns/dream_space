# inventario.py - recursos coletados: converter em combustível/oxigênio e scanner.
import config


def converter(estado, recurso, quantidade=1):
    #R5: troca cristal por combustível ou gelo por oxigênio.

    # `quantidade` tem valor padrão 1. Devolve (deu_certo, mensagem).
    destinos = {"cristal": "combustivel", "gelo": "oxigenio"}
    if recurso not in destinos:
        return False, "Esse recurso não pode ser convertido."
    if estado["inventario"][recurso] < quantidade:
        return False, f"Você não tem {recurso} suficiente."
    alvo = destinos[recurso]
    if estado[alvo] >= config.MAX_RECURSO:
        return False, "O tanque já está cheio."

    estado["inventario"][recurso] -= quantidade
    estado[alvo] = min(config.MAX_RECURSO, estado[alvo] + config.GANHO_CONVERSAO * quantidade)
    return True, f"Convertido! {alvo.capitalize()} agora: {estado[alvo]}/{config.MAX_RECURSO}."


def instalar_scanner(estado):
    # R9: gasta sucatas para instalar o scanner. Devolve (deu_certo, mensagem).
    if estado["scanner"]:
        return False, "O scanner já está instalado."
    if estado["inventario"]["sucata"] < config.CUSTO_SCANNER:
        return False, f"Você precisa de {config.CUSTO_SCANNER} sucatas."
    estado["inventario"]["sucata"] -= config.CUSTO_SCANNER
    estado["scanner"] = True
    return True, "Scanner instalado! Agora você vê os recursos dos planetas."
