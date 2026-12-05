# main.py - orquestrador do Dream Space. Rode com:  python main.py
import diario
import eventos
import galaxia
import historia
import inventario
import nave
import placar
import save_system
import ui
import utils


def main():
    # Mostra o menu inicial e chama a opção escolhida.
    while True:
        utils.limpar_tela()
        ui.mostrar_menu_inicial()
        opcao = utils.pedir_int("> ", 1, 4)

        if opcao == 1:
            novo_jogo()
        elif opcao == 2:
            carregar_jogo()
        elif opcao == 3:
            utils.limpar_tela()
            ui.mostrar_ranking(placar.ler_top())
            utils.pausa()
        else:
            print("Até a próxima viagem, navegador!")
            break


def novo_jogo():
    # Pede o nome, cria o estado inicial e começa a jogar.
    utils.limpar_tela()
    nome = utils.pedir_nome()
    estado = nave.novo_estado(nome)
    diario.limpar()
    diario.registrar(f"{nome} acorda na nave à deriva, sem memória.")
    print("\nVocê acorda em uma nave à deriva. Explore a nave para começar a lembrar.")
    utils.pausa()
    jogar(estado)


def carregar_jogo():
    # Lê o save.pkl e continua de onde parou.
    estado = save_system.carregar()
    if estado is None:
        ui.msg_alerta("Nenhum jogo salvo válido foi encontrado.")
        utils.pausa()
        return
    jogar(estado)


def jogar(estado):
    # Laço principal: mostra a tela, lê a ação e aplica a regra até o jogo acabar.
    while estado["fim"] is None:
        utils.limpar_tela()
        porcentagem, lembrados, total = historia.porcentagem_memoria(estado)
        ui.mostrar_status(estado, galaxia.planeta_atual(estado), porcentagem, lembrados, total)
        ui.mostrar_menu_jogo()
        opcao = utils.pedir_int("> ", 1, 6)

        if opcao == 1:
            tela_saltar(estado)
        elif opcao == 2:
            tela_explorar(estado)
        elif opcao == 3:
            tela_oficina(estado)
        elif opcao == 4:
            utils.limpar_tela()
            ui.mostrar_diario(diario.ler())
            utils.pausa()
        elif opcao == 5:
            if save_system.salvar(estado):
                print("Jogo salvo!")
            else:
                ui.msg_alerta("Não foi possível salvar o jogo.")
            utils.pausa()
        else:
            print("Sair sem salvar? Todo o progresso não salvo será perdido.")
            if utils.pedir_sim_nao("Sair mesmo?"):
                return

        estado["fim"] = nave.verificar_fim(estado)

    fim_de_jogo(estado)


def tela_saltar(estado):
    # Mostra os destinos e executa o salto escolhido.
    destinos = galaxia.listar_destinos(estado)
    if not destinos:
        ui.msg_alerta("Não há destinos conhecidos. Explore para descobrir sinais.")
        utils.pausa()
        return

    utils.limpar_tela()
    ui.mostrar_destinos(destinos, estado["combustivel"])
    escolha = utils.pedir_int("> ", 0, len(destinos))
    if escolha == 0:
        return

    indice = destinos[escolha - 1][0]
    deu_certo, mensagens = galaxia.saltar(estado, indice)
    if deu_certo:
        ui.mostrar_mensagens(mensagens)
        diario.registrar(mensagens[0])
    else:
        ui.mostrar_mensagens(mensagens, ui.Fore.RED)
    utils.pausa()


def tela_explorar(estado):
    # Explora o local atual e mostra o resultado.
    local = galaxia.planeta_atual(estado)
    mensagens, fragmento = eventos.explorar(estado)
    ui.mostrar_mensagens(mensagens)
    diario.registrar(f"Exploração em {local['nome']}: " + "; ".join(mensagens))
    utils.pausa()

    if fragmento is not None:
        ui.mostrar_fragmento(fragmento, len(estado["fragmentos"]))
        diario.registrar(f"Memória {fragmento['id']} recuperada: {fragmento['titulo']}.")


def tela_oficina(estado):
    # Submenu para converter recursos e instalar o scanner.
    while True:
        utils.limpar_tela()
        ui.mostrar_oficina(estado)
        opcao = utils.pedir_int("> ", 0, 3)
        if opcao == 0:
            return
        if opcao == 1:
            deu_certo, mensagem = inventario.converter(estado, "cristal")
        elif opcao == 2:
            deu_certo, mensagem = inventario.converter(estado, "gelo")
        else:
            deu_certo, mensagem = inventario.instalar_scanner(estado)
        print(mensagem)
        utils.pausa()


def fim_de_jogo(estado):
    # Calcula a pontuação, grava no ranking e mostra a tela final.
    venceu = estado["fim"] == "vitoria"
    pontos = nave.calcular_pontuacao(estado, venceu)
    placar.registrar(estado["nome"], pontos)
    diario.registrar(f"Fim de jogo: {'vitória' if venceu else 'derrota'} com {pontos} pontos.")
    ui.mostrar_final(venceu, pontos, estado)
    utils.pausa("Pressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
