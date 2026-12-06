# config.py - todas as constantes do Dream Space em um só lugar.

# Para mudar a dificuldade do jogo, mexa só aqui.

import os

# arquivos
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
ARQ_SAVE = os.path.join(PASTA, "save.pkl")            # jogo salvo (pickle)
ARQ_RANKING = os.path.join(PASTA, "ranking.csv")      # placar (CSV)
ARQ_DIARIO = os.path.join(PASTA, "diario.txt")        # diário de bordo (TXT)

# recursos
MAX_RECURSO = 100            # combustível e oxigênio vão de 0 a 100
COMBUSTIVEL_INICIAL = 50
OXIGENIO_INICIAL = 100
CUSTO_SALTO_OXIGENIO = 8     # R2
GANHO_CONVERSAO = 15         # R5
CUSTO_SCANNER = 5            # R9 (sucatas)
CHANCE_EVENTO = 0.30         # R8

# melhorias da nave

# # chave: (nome, custos em sucatas). A tupla de custos tem um valor por nível:
# o 1º nível custa custos[0], o 2º custa custos[1], e o nível máximo é len(custos).
MELHORIAS = {
    "tanque_combustivel": ("Tanque de combustível", (4, 6)),
    "tanque_oxigenio": ("Tanque de oxigênio", (5, 7)),
    "propulsor": ("Propulsor eficiente", (5, 8)),
}
# qual recurso cada melhoria de tanque guarda
TANQUES = {"tanque_combustivel": "combustivel", "tanque_oxigenio": "oxigenio"}
BONUS_TANQUE = 25             # cada nível de tanque aumenta a capacidade em 25 (e já vem abastecido)
DESCONTO_COMBUSTIVEL = 0.20   # cada nível do propulsor poupa 20% do combustível do salto
DESCONTO_OXIGENIO = 1         # 1 de oxigênio por salto

# planetas
# Tupla de tipos de planetas comuns (não muda nunca)
TIPOS_COMUNS = ("Rochoso", "Gelado", "Vulcânico", "Oceânico")

NOMES_COMUNS = ["Kepra-3", "Orin", "Talos", "Nebra", "Lumen",
                "Cora", "Drax", "Pyra", "Yuna", "Vesta"]

# Locais da história: (fragmento, tipo, nome). Lista de tuplas.
HISTORIA = [
    (4, "Árido", "Ashar"),
    (5, "Tempestuoso", "Zephra"),
    (6, "Lua de gelo", "Glacia"),
    (7, "Selva", "Silvara"),
    (8, "Kepler", "Kepler"),
]

# Recursos de cada tipo: {recurso: (mínimo, máximo)}
RECURSOS_POR_TIPO = {
    "Nave": {},
    "Rochoso": {"sucata": (2, 4)},
    "Gelado": {"gelo": (2, 4)},
    "Vulcânico": {"cristal": (2, 4)},
    "Oceânico": {"gelo": (1, 2), "cristal": (1, 2)},
    "Árido": {"sucata": (2, 4)},
    "Tempestuoso": {"cristal": (1, 3)},
    "Lua de gelo": {"gelo": (2, 4)},
    "Selva": {"gelo": (1, 2), "cristal": (1, 2)},
    "Kepler": {},
}

# exploração
CUSTO_EXPLORAR_PADRAO = 13                           # R3
CUSTO_EXPLORAR = {"Nave": 5, "Vulcânico": 18}        # exceções
LIMITE_PADRAO = 2                                    # R4
LIMITE_EXPLORACOES = {"Nave": 3, "Kepler": 1}        # exceções
EVENTOS = ["tempestade", "pane", "achado"]

# Chaves que um save válido precisa ter
CHAVES_DO_ESTADO = ("nome", "combustivel", "oxigenio", "inventario", "scanner",
                    "turnos", "local", "planetas", "fragmentos", "fim")

# história
# Os 8 fragmentos de memória: (número, título, texto). Tuplas, porque a história não muda.
# O jogo cria o campo "lembrada" (sempre False) em historia.criar_fragmentos().
FRAGMENTOS = [
    (1, "O despertar",
     "O frio é a primeira coisa que existe. Um frio metálico, "
     "absoluto, que morde a pele e congela o ar nos pulmões. Depois,"
     " o som. Um zumbido grave e rítmico, cortado por um bipe "
     "estridente que parece perfurar meu crânio. Meus olhos se abrem"
     " com esforço extremo. A visão está turva, banhada por uma luz "
     "vermelha de emergência que pulsa como um coração doente nas "
     "paredes estreitas. Vidro embaçado à minha frente. Não há ar "
     "suficiente. Minhas mãos tremem violentamente ao empurrar a "
     "escotilha da cápsula de estase, e o metal cede com um chiado "
     "longo de despressurização. Caio de joelhos em um chão de aço. "
     "O vazio do espaço sideral me encara através de uma grande "
     "janela estilhaçada à direita. O que é isso? Onde estou? O "
     "silêncio da nave morta é a única resposta."),
    (2, "O nome",
     "Ainda no chão gelado, meus dedos esbarram em um pequeno objeto"
     " perto da base da cápsula. Um isqueiro prateado, arranhado, "
     "com uma estrela torta gravada na lateral. Ao tocá-lo, o frio "
     "do metal acende uma faísca solitária na escuridão da minha "
     "mente. Elias. Meu nome é Elias. O cheiro de querosene e poeira"
     " invade minhas lembranças por um segundo. Eu costumava girar "
     "esse isqueiro entre os nós dos dedos quando estava tenso, um "
     "truque irritante que sempre fazia alguém suspirar de "
     "impaciência. Mas quem? Elias. O nome ecoa na minha cabeça, mas"
     " o homem a quem ele pertence ainda parece um eco distante, um "
     "fantasma habitando meu próprio corpo. Quem sou eu?"),
    (3, "A tripulação",
     "Caminhando pelos corredores retorcidos às escuras, o feixe de "
     "luz de uma lanterna improvisada ilumina três trajes espaciais "
     "vazios pendurados na eclusa de ar. O oxigênio prende na minha "
     "garganta. Maya. O nome dela vem como um soco físico no peito. "
     "Nossa engenheira-chefe, sempre com os dedos sujos de graxa "
     "magnética e um sorriso cínico que escondia seu pavor do "
     "silêncio. E Kael. O grandalhão Kael, nosso biólogo, que "
     "passava mais tempo sussurrando para suas mudas de carvalho no "
     "laboratório hidropônico do que falando com humanos. Eu os "
     "amava. Nós dividíamos o gosto horrível da ração sintética, "
     "ríamos das mesmas piadas ruins no refeitório apertado. A dor "
     "da ausência deles é aguda e real. Eu não estava sozinho. Onde "
     "estão eles?"),
    (4, "A missão",
     "Meus pés tocam o solo poeirento e cinzento do primeiro planeta"
     " que consigo alcançar com o pequeno módulo de exploração. É um"
     " mundo árido, asfixiado por uma atmosfera morta. Caminhar por "
     "esses desfiladeiros sem vida desperta um pavor antigo e "
     "familiar. Enterrada na areia, encontro uma sonda de "
     "reconhecimento da nossa frota. Ao conectar meu traje aos dados"
     " enferrujados, a verdade inunda minha tela. Não éramos "
     "exploradores sem rumo. Estávamos fugindo. A Terra havia se "
     "tornado exatamente como este deserto tóxico sob minhas botas. "
     "Nossa nave carregava os últimos embriões e o banco de sementes"
     " da humanidade. Nosso destino era o Setor Kepler, e eu era o "
     "navegador responsável por guiar nosso futuro. Olhando para a "
     "poeira alienígena varrida pelo vento escuro, a pergunta ecoa "
     "em meu capacete: se Kepler era nosso destino, o que estávamos "
     "fazendo aqui, perdidos nesta rota desconhecida?"),
    (5, "A tempestade",
     "O clima no próximo sistema é um pesadelo. Pouso em um planeta "
     "onde furacões rasgam céus roxos e os trovões fazem a crosta "
     "tremer. A cada relâmpago que cega meu visor, minha mente é "
     "arremessada com violência para o passado. O estrondo da "
     "tempestade local vira o som do casco da minha nave quebrando. "
     "Sirenes berrando. Luzes cegantes. A tempestade estelar. Um "
     "furacão de radiação e plasma cósmico que nos engoliu do nada. "
     "O painel cuspindo faíscas. Maya gritando pelo comunicador. "
     "Kael correndo para selar as comportas. A pressão esmagando a "
     "gravidade artificial. Escudos em cinco por cento. Zero "
     "visibilidade. Eu arrasto minhas botas pela lama deste mundo "
     "alienígena, lutando contra o vento feroz, mas minhas mãos "
     "sentem apenas o manche da nave vibrando em agonia. O que deu "
     "errado?"),
    (6, "A escolha",
     "Em uma lua de gelo profundo, meus rastreadores captam um sinal"
     " metálico. Escavo a neve endurecida e meu coração para: são os"
     " destroços gigantescos do convés de navegação da nossa nave, "
     "que caiu aqui há sabe-se lá quanto tempo. A caixa-preta ainda "
     "tem um resquício de energia. Ao baixar os dados da trajetória "
     "final, o frio cortante desta lua não é nada perto do gelo que "
     "toma conta da minha alma. A tempestade ia destroçar o módulo "
     "de carga com as sementes. Se eu mantivesse a rota de fuga, "
     "salvaria o módulo de comando com nós três, mas a esperança "
     "humana morreria. Lembro das minhas mãos suando. Da voz de Maya"
     " quebrando, implorando. Do olhar silencioso de Kael. Os dados "
     "na tela mostram minha decisão: eu desviei a rota. Usei o nosso"
     " próprio módulo como escudo físico contra a radiação para "
     "proteger a carga e ejetá-la em segurança rumo a Kepler. Eu "
     "condenei minha tripulação. O que eu fiz?"),
    (7, "O acidente",
     "A densa selva de um planeta hostil devorou as ferragens do que"
     " sobrou da engenharia e do laboratório da nave. Cortando a "
     "vegetação alienígena com ferramentas pesadas, abro caminho até"
     " a eclusa destruída. E então, eu encontro. Os trajes "
     "esmagados. Kael foi lançado contra os tanques quando a espinha"
     " da nave partiu no choque. O traje de Maya não resistiu à "
     "despressurização e ao fogo químico. Caio de joelhos na "
     "vegetação úmida. A memória final volta: o ar queimando meus "
     "pulmões enquanto eu tentava arrastá-los em vão, até me trancar"
     " na única cápsula de emergência funcional. A radiação daquela "
     "manobra suicida fritou o núcleo de suporte da cápsula. Meu "
     "cérebro foi forçado a um reinício bruto, apagando tudo para "
     "não ceder ao trauma do coma. Fiquei sozinho. Por que perdi a "
     "memória? Porque a verdade, enterrada junto com meus amigos "
     "nesta selva distante, era insuportável."),
    (8, "O regresso",
     "A atmosfera ao meu redor não precisa de filtros. Tiro o "
     "capacete. O céu é de um azul profundo, e o vento carrega o "
     "cheiro de terra úmida e vida nova. Enfim, cheguei a Kepler. No"
     " centro de um vale verdejante imenso, ergue-se o módulo de "
     "carga ejetado da Expedição Árion, intacto, com seus sistemas "
     "automatizados já cultivando os primeiros carvalhos de Kael no "
     "solo alienígena. Caminho até a estrutura de metal e toco sua "
     "superfície aquecida pelo novo sol. Maya e Kael ficaram para "
     "trás, espalhados pelas cicatrizes da galáxia que acabei de "
     "cruzar, mas o nosso sacrifício floresceu. Não sou mais o "
     "fantasma que acordou congelado e sem nome. Sou Elias, o último"
     " navegador. A Terra se foi, mas nós sobrevivemos. Olho para o "
     "horizonte infinito deste mundo intocado, aperto o velho "
     "isqueiro prateado no bolso e respiro fundo o primeiro ar puro "
     "da nova humanidade. E agora? Agora, nós começamos de novo."),
]
