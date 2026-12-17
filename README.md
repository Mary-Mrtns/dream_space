# Dream Space
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20progresso-yellow?style=flat&logo=status)

> Jogo de exploração espacial e sobrevivência para o terminal, feito em Python.
> Você acorda numa nave à deriva, sem memória. Explore planetas, administre oxigênio e combustível e recupere os fragmentos da sua história.

---

## Sobre o projeto

O **Dream Space** foi desenvolvido como **trabalho acadêmico** da disciplina de **Laboratório de Programação** do curso de **Engenharia de Software (ULBRA)**, no **Trabalho Prático 3 — Projeto de Jogo em Grupo**.

O objetivo do trabalho era criar, documentar e apresentar um jogo de terminal original em Python, aplicando o conteúdo da disciplina: funções, listas, tuplas, dicionários, módulos, arquivos (TXT, CSV e pickle), tratamento de erros e bibliotecas externas.

Por ser um projeto de estudo, o código é organizado em **módulos pequenos, com uma responsabilidade cada**, e comentado para facilitar a leitura. O jogo continua em evolução (veja [Futuras atualizações](#-futuras-atualizações)).

**Grupo:** [Mary](https://github.com/Mary-Mrtns) · [@doutran](https://github.com/doutran) · [@ricardoweb789](https://github.com/ricardoweb789)

---

## Como é o jogo

Você acorda dentro de uma cápsula, em uma nave destroçada, sem lembrar quem é. Para descobrir sua história, é preciso explorar planetas, juntar recursos para continuar vivo e recuperar **8 fragmentos de memória**.

- **Não existe combate.** O desafio é decidir para onde ir com recursos limitados.
- **O mapa muda a cada partida**: planetas sorteados em posições diferentes.
- **A história é revelada aos poucos**: cada fragmento recuperado mostra no mapa o próximo lugar a visitar.
- Uma partida dura em média de **15 a 20 minutos**.

### Como ganhar e como perder

| Resultado | Condição |
|---|---|
| Vitória | recuperar os 8 fragmentos (memória em 100%) |
| Derrota | o oxigênio chega a 0, ou o combustível não basta para nenhum salto e não há mais o que explorar ou converter |

### Recursos

| Recurso | Para que serve |
|---|---|
| Gelo | convertido em **oxigênio** (+15 cada) |
| Cristal | convertido em **combustível** (+15 cada) |
| Sucata | 5 sucatas instalam o **scanner**, que mostra os recursos de cada planeta antes do salto |

### Regras principais

- **Saltar** custa combustível (igual à distância entre os planetas) e 8 de oxigênio.
- **Explorar** custa 13 de oxigênio (18 em planeta vulcânico, 5 na nave) e rende recursos.
- Cada lugar pode ser explorado **no máximo 2 vezes**.
- Depois de explorar um planeta há **30% de chance de um evento**: tempestade (−10 de oxigênio), pane (−10 de combustível) ou achado raro (+2 sucatas).
- O jogo começa com **50 de combustível** e **100 de oxigênio** (máximo de 100 em cada).

### Pontuação (ranking)

- **Vitória:** 1000 + oxigênio restante + combustível restante + 50 por planeta explorado − 5 por turno gasto.
- **Derrota:** 100 por fragmento recuperado + 20 por planeta explorado.

---

## Instalação

**Requisitos:** Python 3.10 ou mais novo e `pip`.

```bash
# (opcional, recomendado) criar um ambiente virtual
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux / Mac

# instalar a biblioteca externa (colorama)
pip install -r requirements.txt
```

## Como jogar

```bash
python main.py
```

Menu inicial: **1** Novo jogo · **2** Carregar · **3** Ranking · **4** Sair.

Durante o jogo, digite o número da opção e aperte Enter:

| Opção | O que faz |
|---|---|
| 1 - Saltar | viaja para outro planeta (gasta combustível e oxigênio) |
| 2 - Explorar | explora o local atual: recursos, fragmentos de memória e eventos |
| 3 - Converter | troca cristal por combustível, gelo por oxigênio e instala o scanner |
| 4 - Diário | mostra o diário de bordo |
| 5 - Salvar | grava o jogo em `dados/save.pkl` |
| 6 - Sair | volta ao menu inicial |

**Dicas**
- Comece explorando a **nave**: é lá que as primeiras memórias aparecem.
- Fique de olho nas barras de oxigênio e combustível, e converta recursos antes que acabem.
- Se as barras aparecerem com símbolos estranhos, use o Windows Terminal ou o terminal do VS Code (precisa de UTF-8).

**Aviso sobre o save:** o jogo salvo usa `pickle`. Nunca carregue um arquivo `.pkl` que veio de outra pessoa, porque ele pode executar código.

---

## Estrutura do projeto

```
dream_space/
├── main.py           # orquestrador: menu e laço principal
├── config.py         # constantes, caminhos e textos da história
├── utils.py          # entrada validada (pedir_int, pedir_nome...)
├── nave.py           # estado do jogador, fim de jogo e pontuação
├── galaxia.py        # planetas, distâncias, destinos e saltos
├── eventos.py        # explorar e eventos aleatórios
├── inventario.py     # converter recursos e scanner
├── historia.py       # fragmentos de memória
├── save_system.py    # salvar e carregar (pickle)
├── placar.py         # ranking (CSV)
├── diario.py         # diário de bordo (TXT)
├── ui.py             # telas e cores (colorama)
├── dados/
│   ├── ranking.csv   # placar
│   ├── save.pkl      # criado ao salvar
│   └── diario.txt    # criado ao começar um jogo novo
├── requirements.txt
└── README.md
```

**Regra do projeto:** os módulos de regras não imprimem nada, e a interface não decide nada. Assim dá para mudar uma parte sem quebrar as outras.

## Conceitos de programação aplicados

| Conceito | Onde aparece |
|---|---|
| Laços e condicionais | `main.jogar()` (`while` e `if/elif`), `eventos.explorar()` (`for`) |
| Funções com retorno e valor padrão | `inventario.converter(estado, recurso, quantidade=1)` |
| Dicionário | estado do jogo e inventário (`nave.novo_estado()`) |
| Lista | mapa como lista de dicionários (`galaxia.criar_galaxia()`) |
| Tupla | posição `(x, y)` dos planetas e constantes em `config.py` |
| Conjunto (set) | posições já usadas (`galaxia.nova_posicao()`) |
| List comprehension | `historia.criar_fragmentos()`, `diario.ler()` |
| Strings e f-strings | `utils.pedir_nome()`, `ui.mostrar_status()` |
| Arquivo TXT | diário de bordo (`diario.py`) |
| Arquivo CSV | ranking com `DictReader` e `DictWriter` (`placar.py`) |
| pickle | salvar e carregar o jogo (`save_system.py`) |
| `try/except` | acesso a arquivos e entrada do jogador (`utils.pedir_int()`) |
| Módulos próprios e da biblioteca padrão | 12 arquivos `.py`; `random`, `math`, `pickle`, `csv`, `os`, `datetime`, `textwrap` |
| Biblioteca externa (pip) | `colorama`, listada em `requirements.txt` |

---

## Futuras atualizações

O Dream Space ainda vai crescer. Ideias planejadas para deixar o jogo mais dinâmico (sem data definida):

- [ ] **Níveis de dificuldade** (fácil, médio e difícil), ajustando custos e recursos em `config.py`.
- [ ] **Mais eventos aleatórios**, com **escolhas** do jogador (arriscar ou recuar) e consequências diferentes.
- [ ] **Mais planetas e tipos de ambiente**, com perigos e recursos novos.
- [ ] **Mais melhorias para a nave** além do scanner (tanques maiores, propulsor mais eficiente).
- [ ] **Finais diferentes**, que dependem das escolhas e do estado da nave.
- [ ] **Vários espaços de save**, para guardar mais de um jogo ao mesmo tempo.
- [ ] **Ranking mais completo**, com filtros e estatísticas por partida.

Sugestões são bem-vindas.

---

## Equipe

[Mary](https://github.com/Mary-Mrtns) · [@doutran](https://github.com/doutran) · [@ricardoweb789](https://github.com/ricardoweb789)

Projeto acadêmico — Laboratório de Programação, Engenharia de Software (ULBRA), 2026.
