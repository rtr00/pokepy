POKEPY - Projeto Final de Python
=================================

INTEGRANTES DO GRUPO
--------------------
Versao original (3VA), feita em grupo:
- Alefi Matheus
- Joao Anthony
- [NOME COMPLETO DE QUEM ENTREGA A FINAL] (conta GitHub: rtr00)

Versao final (esta entrega): feita apenas por
[NOME COMPLETO DE QUEM ENTREGA A FINAL] (conta GitHub: rtr00),
pois somente este integrante seguiu para a final.


DESCRICAO DO PROJETO
--------------------
O PokePy e um jogo de batalha Pokemon feito em Python e jogado no terminal.
O jogador controla um Pikachu, explora em busca de pokemons selvagens e
batalha contra eles por turnos. Durante a batalha e possivel atacar, usar
itens ou fugir. Os pokemons derrotados nao viram capturados: para capturar
e preciso usar uma Pokebola antes de derrota-los.


O QUE MUDOU EM RELACAO A VERSAO DA 3VA
--------------------------------------
Novas funcionalidades:
- Pokebola: o jogador pode tentar capturar o pokemon durante a batalha.
  Quanto menos vida o pokemon tem, maior a chance de captura.
- Pocao: cura o Pikachu durante a batalha (gasta o turno).
- Pokedex: mostra os pokemons ja encontrados e quais foram capturados.
- Mochila: mostra os itens e as quantidades.
- Opcao de fugir da batalha.
- Ao dormir, o Pikachu recupera toda a vida.

Correcoes:
- O dano dos ataques nao era aplicado, pois a busca era feita pelo nome em
  um dicionario organizado por codigo. Agora a funcao pegar_dano procura
  pelo campo "nome" de cada ataque.
- A vida do inimigo era buscada com um numero (1 a 7), mas os codigos dos
  pokemons sao textos ("01" a "07"). Por isso a vida vinha 0 e toda batalha
  acabava no primeiro ataque. Agora o codigo e usado corretamente.
- Depois de uma batalha o jogo sorteava outro pokemon sem parar e nao
  voltava ao menu. Agora a batalha termina e o jogador volta ao menu.
- O programa usava aspas duplas dentro de f-string, que so funciona no
  Python 3.12 ou mais novo. Isso foi corrigido.
- A vida do inimigo e reiniciada a cada batalha.
- O jogo nao fecha mais com erro quando o jogador digita uma letra ou deixa
  o campo vazio.
- Quando o Pikachu e derrotado ele e curado e o jogador volta ao menu.

Organizacao do codigo:
- O codigo repetido das batalhas foi trocado por funcoes (batalha,
  turno_jogador, turno_inimigo, usar_item, explorar, dormir, etc.).
- O ataque agora e escolhido pelo indice da lista de golpes, sem varios
  if/elif.
- O arquivo .gitignore foi adicionado e a pasta __pycache__ foi removida.


ARQUIVOS DO PROJETO
-------------------
pokepyF.py     - arquivo principal: menu, batalha, captura, pokedex, mochila.
caixa_texto.py - funcoes de texto e de consulta de dados (dano, vida,
                 leitura segura das opcoes digitadas).
pokemons.py    - dados dos pokemons (nome, vida, nivel, tipo e ataques).
ataques.py     - dados dos ataques (nome, dano, tipo e PP).
itens.py       - itens da mochila (Pokebola e Pocao) e suas quantidades.
.gitignore     - evita enviar a pasta __pycache__ para o GitHub.


COMO EXECUTAR (PASSO A PASSO)
-----------------------------
1. Instale o Python 3.10 ou mais novo (https://www.python.org/downloads/).
2. Baixe o projeto: no GitHub clique em "Code" > "Download ZIP" e extraia,
   ou use: git clone <link-do-repositorio>
3. Abra a pasta do projeto no terminal (ou no VS Code).
4. Execute o comando:
       python pokepyF.py
   (no Linux/Mac pode ser necessario usar: python3 pokepyF.py)
5. Siga o menu digitando o numero da opcao e apertando Enter.

Como jogar:
- Menu principal: 1 Explorar, 2 Dormir, 3 Pokedex, 4 Mochila, 5 Sair.
- Na batalha: 1 Atacar, 2 Usar item, 3 Fugir.
- Para capturar: em "Usar item" escolha a Pokebola. Se falhar, o pokemon
  ataca em seguida.


BIBLIOTECAS UTILIZADAS
----------------------
Somente bibliotecas padrao do Python (nao precisa instalar nada com pip):
- random : sorteio do pokemon, do ataque do inimigo e da captura.
- time   : pequena pausa ao jogar a Pokebola.


DIVISAO DAS RESPONSABILIDADES
-----------------------------
Versao da 3VA (grupo):
- Alefi Matheus: codigo geral do jogo (menu, batalha e fluxo do programa).
- Joao Anthony: ataques (ataques.py) e itens (itens.py).
- [NOME COMPLETO DE QUEM ENTREGA A FINAL]: biblioteca de pokemons
  (pokemons.py).

Versao final (apenas o integrante que seguiu para a final):
- Ajustes e melhorias do projeto: organizacao do codigo em funcoes,
  escolha do ataque pelo indice, correcao dos erros de logica, validacao
  das entradas, Pokebola/captura, Pocao, Pokedex, Mochila, README e video.
