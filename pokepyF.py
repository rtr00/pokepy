import random
import time
import itens
from pokemons import pokes_geral
from caixa_texto import apareceu_poke, caixa_texto_ataques, pegar_dano, pegar_vida_por_id, ler_opcao

ID_PLAYER = "01"
HP_MAX_PLAYER = 1000
MULTIPLICADOR_VIDA_INIMIGO = 10

jogador = {
    "hp": HP_MAX_PLAYER,
    "encontrados": [],
    "capturados": []
}


def listar_itens():
    disponiveis = []
    for cod in itens.inve_Iplayer:
        if itens.inve_Iplayer[cod]["quantidade"] > 0:
            disponiveis.append(cod)
    return disponiveis


def mostrar_mochila():
    print("\n===== MOCHILA =====")
    for cod in itens.inve_Iplayer:
        item = itens.inve_Iplayer[cod]
        print(f"{item['nome']} ({item['tipo']}) x{item['quantidade']}")


def usar_item(id_inimigo, vida_inimigo, vida_max):
    disponiveis = listar_itens()
    if len(disponiveis) == 0:
        print("Sua mochila está vazia!")
        return "voltar"

    print("\nQual item usar?")
    for i in range(len(disponiveis)):
        item = itens.inve_Iplayer[disponiveis[i]]
        print(f"{i + 1}. {item['nome']} x{item['quantidade']}")
    print("0. Voltar")

    escolha = ler_opcao(0, len(disponiveis))
    if escolha == 0:
        return "voltar"

    item = itens.inve_Iplayer[disponiveis[escolha - 1]]
    item["quantidade"] -= 1

    if item["tipo"] == "Cura":
        jogador["hp"] += item["cura"]
        if jogador["hp"] > HP_MAX_PLAYER:
            jogador["hp"] = HP_MAX_PLAYER
        print(f"Você usou {item['nome']}! HP do Pikachu: {jogador['hp']}/{HP_MAX_PLAYER}")
        return "curou"

    nome = pokes_geral[id_inimigo]["nome"]
    chance = 0.3 + 0.6 * (1 - vida_inimigo / vida_max)
    print(f"Você jogou a {item['nome']}...")
    time.sleep(1)
    if random.random() < chance:
        print(f"Parabéns! Você capturou {nome}!")
        jogador["capturados"].append(id_inimigo)
        return "capturou"
    print(f"{nome} escapou da {item['nome']}!")
    return "falhou"


def turno_jogador():
    player = pokes_geral[ID_PLAYER]
    caixa_texto_ataques(player)
    escolha = ler_opcao(1, len(player["ataques"]))
    golpe = player["ataques"][escolha - 1]
    dano = pegar_dano(golpe)
    print(f"Pikachu usou {golpe} e causou {dano} de dano!")
    return dano


def turno_inimigo(id_inimigo):
    inimigo = pokes_geral[id_inimigo]
    golpe = random.choice(inimigo["ataques"])
    dano = pegar_dano(golpe)
    print(f"{inimigo['nome']} usou {golpe} e causou {dano} de dano!")
    return dano


def batalha(id_inimigo):
    nome_inimigo = pokes_geral[id_inimigo]["nome"]
    vida_max = pegar_vida_por_id(id_inimigo) * MULTIPLICADOR_VIDA_INIMIGO
    vida_inimigo = vida_max

    if id_inimigo not in jogador["encontrados"]:
        jogador["encontrados"].append(id_inimigo)

    apareceu_poke(nome_inimigo)

    while True:
        print(f"\nPikachu: {jogador['hp']}/{HP_MAX_PLAYER}   {nome_inimigo}: {vida_inimigo}/{vida_max}")
        print("O que você vai fazer ?")
        print("1. Atacar  2. Usar item  3. Fugir")
        opcao = ler_opcao(1, 3)

        if opcao == 1:
            vida_inimigo -= turno_jogador()
            if vida_inimigo <= 0:
                print(f"Você derrotou {nome_inimigo}!")
                return

        elif opcao == 2:
            resultado = usar_item(id_inimigo, vida_inimigo, vida_max)
            if resultado == "capturou":
                return
            if resultado == "voltar":
                continue

        else:
            print("Você fugiu da batalha!")
            return

        jogador["hp"] -= turno_inimigo(id_inimigo)
        if jogador["hp"] <= 0:
            print("Seu Pikachu foi derrotado!")
            print("Você corre para o Centro Pokémon e ele é curado...")
            jogador["hp"] = HP_MAX_PLAYER
            return


def explorar():
    ids = []
    for cod in pokes_geral:
        if cod != ID_PLAYER:
            ids.append(cod)
    batalha(random.choice(ids))


def dormir():
    jogador["hp"] = HP_MAX_PLAYER
    print("Zzz... Seu Pikachu descansou e recuperou toda a vida!")


def mostrar_pokedex():
    print("\n===== POKÉDEX =====")
    for cod in pokes_geral:
        if cod == ID_PLAYER:
            continue
        if cod in jogador["encontrados"]:
            poke = pokes_geral[cod]
            if cod in jogador["capturados"]:
                capturado = "SIM"
            else:
                capturado = "não"
            print(f"#{cod} {poke['nome']}")
            print("   Tipo:", poke["tipo"])
            print("   Nível:", poke["lvl"])
            print("   Capturado:", capturado)
            texto_ataques = ""
            for ataque in poke["ataques"]:
                texto_ataques = texto_ataques + ataque + ", "
            print("   Ataques:", texto_ataques[:-2])
        else:
            print(f"#{cod} ???")
    print(f"Capturados: {len(jogador['capturados'])}")


def menu_principal():
    while True:
        print("\nO que você quer fazer agora ?")
        print("1. Explorar em busca de pokemons")
        print("2. Dormir")
        print("3. Pokédex")
        print("4. Mochila")
        print("5. Sair")
        opcao = ler_opcao(1, 5)

        if opcao == 1:
            explorar()
        elif opcao == 2:
            dormir()
        elif opcao == 3:
            mostrar_pokedex()
        elif opcao == 4:
            mostrar_mochila()
        else:
            break


def main():
    print("Bem vindo ao mundo PokePy, você vera criaturas fantásticas")
    print("Você tem um Pikachu")
    print("Você quer começar agora ?")
    print("1. Sim")
    print("2. Não(sair)")
    if ler_opcao(1, 2) == 1:
        menu_principal()
    print("Até a próxima!")


main()
