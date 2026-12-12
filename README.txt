POKEPY - Projeto Final de Python
=================================

INTEGRANTES DO GRUPO
--------------------
Versao original (3VA), feita em grupo:
- Alefi Matheus
- Joao Anthony
- Robert Ferreira da Silva (conta GitHub: rtr00)

Versao final esta entrega: feita apenas por
Robert Ferreira da Silva (conta GitHub: rtr00),
Só eu to na final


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
- A vida do inimigo e reiniciada a cada batalha.
- O jogo nao fecha mais com erro quando o jogador digita uma letra ou deixa
  o campo vazio.
- Quando o Pikachu e derrotado ele e curado e o jogador volta ao menu.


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
