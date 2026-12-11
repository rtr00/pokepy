from ataques import ataques
from pokemons import pokes_geral

DANO_PADRAO = 10


def apareceu_poke(nome):
    print("Você encontrou um ", nome)


def caixa_texto_ataques(pokemon):
    golpes = pokemon["ataques"]
    print("_" * 73)
    print("\n")
    texto = ""
    for i in range(len(golpes)):
        texto += f"  {i + 1}-{golpes[i]}  "
    print(texto)
    print("\n")
    print("_" * 73)


def pegar_dano(nome_ataque):
    nome_procurado = nome_ataque.strip().lower()
    for codigo in ataques:
        dados_ataque = ataques[codigo]
        if dados_ataque["nome"].strip().lower() == nome_procurado:
            return dados_ataque["dano"]
    return DANO_PADRAO


def pegar_vida_por_id(codigo_pokemon):
    dados_pokemon = pokes_geral.get(codigo_pokemon)
    if dados_pokemon is None:
        return 0
    return dados_pokemon.get("vida")


def ler_opcao(minimo, maximo):
    while True:
        texto = input("> ")
        if texto.isdigit() and minimo <= int(texto) <= maximo:
            return int(texto)
        print(f"Opção inválida! Digite um número de {minimo} a {maximo}.")
