import random
import json
from pathlib import Path
import time
from colorama import init, Fore, Style
init()


#Título:
def mostrarTitulo():
    titulo = """
    ███████████████████████████
    ███████▀▀▀░░░░░░░▀▀▀███████
    ████▀░░░░░░░░░░░░░░░░░▀████
    ███│░░░░░░░░░░░░░░░░░░░│███
    ██▌│░░░░░░░░░░░░░░░░░░░│▐██
    ██░└┐░░░░░░░░░░░░░░░░░┌┘░██
    ██░░└┐░░░░░░░░░░░░░░░┌┘░░██
    ██░░┌┘▄▄▄▄▄░░░░░▄▄▄▄▄└┐░░██
    ██▌░│██████▌░░░▐██████│░▐██ 
    ███░│▐███▀▀░░▄░░▀▀███▌│░███
    ██▀─┘░░░░░░░▐█▌░░░░░░░└─▀██
    ██▄░░░▄▄▄▓░░▀█▀░░▓▄▄▄░░░▄██
    ████▄─┘██▌░░░░░░░▐██└─▄████
    █████░░▐█─┬┬┬┬┬┬┬─█▌░░█████
    ████▌░░░▀┬┼┼┼┼┼┼┼┬▀░░░▐████
    █████▄░░░└┴┴┴┴┴┴┴┘░░░▄█████
    ███████▄░░░░░░░░░░░▄███████
    ██████████▄▄▄▄▄▄▄██████████
    """ 
    time.sleep(1)
    print(titulo)
    time.sleep(1)
    print(f'     {Fore.LIGHTYELLOW_EX}>> Bem-Vindo ao UNICODE RPG!{Style.RESET_ALL}')
    time.sleep(1)


#Criar Jogo:
def criarJogo():
    global player
    inv = []
    while True:
        time.sleep(0.5)
        print(f'{Fore.LIGHTMAGENTA_EX}\n     == Menu Principal ==')
        time.sleep(0.5)
        print(f'     >> 1. Novo Jogo')
        time.sleep(0.5)
        print(f'     >> 2. Continuar Jogo')
        time.sleep(0.5)
        search = int(input(f'     >> '))
        print(f'\n{Style.RESET_ALL}')
        time.sleep(0.5)
        if search == 1:
            time.sleep(0.5)
            nome = input(f'{Fore.LIGHTYELLOW_EX}     >> Nickname:')
            print(f'\n{Style.RESET_ALL}')
            time.sleep(0.5)
            player = {
                'nome': nome,
                'lv': 1,
                'exp': 0,
                'expMax':25,
                'hp': 100.0,
                'hpMax': 100,
                'dano': 25,
                'inv': inv,
            }
            break
        elif search == 2:
            try:
                with open('player.json', 'r', encoding='utf-8') as f:
                    jogador = json.load(f)
                    player = jogador
                print(f'{Fore.LIGHTMAGENTA_EX}     >> Continuando Jogo...\n')
                time.sleep(0.5)
                print(f'     >> Bem-Vindo {player['nome']}{Style.RESET_ALL}')
                time.sleep(0.5)
            except FileNotFoundError:
                print(f'{Fore.LIGHTRED_EX}      >> Arquivo não encontrado.\n{Style.RESET_ALL}')
                time.sleep(0.5)
                continue
            break
        else:
            print(f'{Fore.LIGHTRED_EX}     >> Opção Não Encontrada!\n{Style.RESET_ALL}')
            time.sleep(0.5)
    


#Sorteando Monstro:
def sortearMonstro(lvJogador):
    level = random.randint(1,lvJogador+10)
    slime = {'nome': 'Slime','lv': level,'hp': 50 + 0.5 * level,'dano': 15 + 0.5 * level,'exp': 5 + 1.5 * level,}
    goblin = {'nome': 'Goblin','lv': level,'hp': 75 + 0.75 * level,'dano': 20 + 0.75 * level,'exp': 7 + 2 * level,}
    troll = {'nome': 'Troll','lv': level,'hp': 100 + 1 * level,'dano': 25 + 1 * level,'exp': 9 + 2.5 * level,}
    orc = {'nome': 'Orc','lv': level,'hp': 125 + 1.25 * level,'dano': 30 + 1.25 * level,'exp': 11 + 3 * level,}
    mumia = {'nome': 'Múmia','lv': level,'hp': 150 + 1.5 * level,'dano': 35 + 1.5 * level,'exp': 13 + 3.5 * level,}
    quimera = {'nome': 'Quimera','lv': level,'hp': 175 + 1.75 * level,'dano': 40 + 1.75 * level,'exp': 15 + 4 * level,}
    dragao = {'nome': 'Dragão','lv': level,'hp': 200 + 2 * level,'dano': 50 + 2 * level,'exp': 20 + 5 * level,}


    if lvJogador < 10:
        npc = random.choice([slime, goblin, troll])
        return npc
    elif lvJogador < 25:
        npc = random.choice([troll, orc, mumia, quimera])
        return npc
    else:
        npc = dragao
        return dragao
    

#Perfil do Monstro:
#def exibirMonstro(npc):
#    print(
#        f"     >>Nome: {npc['nome']} | Level: {npc['lv']} | Dano: {npc['dano']} | HP: {npc['hp']} | EXP: {npc['exp']}\n"
#    )


#Perfil do Player:
def exibirPlayer():
    time.sleep(0.5)
    print(
        f'{Fore.BLUE}     >> Nome: {player['nome']} | Level: {player['lv']} | Dano: {player['dano']} |  HP: {player['hp']}/{player['hpMax']} | EXP: {player['exp']}/{player['expMax']} | INV: {player['inv']}\n{Style.RESET_ALL}'
    )
    time.sleep(0.5)

#Ataque Entre Player e Monstro, e Vice-Versa:
def ataque(ataqueNome, ataqueDano, defesaNome, defesaHp, defesaForca):
    atkC = [0,1.25,1.5,1.75,2]
    defC = [0,1.25,1.5,1.75,2]
    ataqueCritico  = random.choice(atkC)
    defesaCritico  = random.choice(defC)

    if ataqueCritico >= 1.5:
        time.sleep(0.5)
        print(f'{Fore.LIGHTYELLOW_EX}     >> O {ataqueNome} Acertou Um Ataque Crítico Efetivo!{Style.RESET_ALL}')
        time.sleep(0.5)
    elif ataqueCritico > 0:
        time.sleep(0.5)
        print(f'{Fore.LIGHTYELLOW_EX}     >> O {ataqueNome} Acertou Um Ataque Crítico!{Style.RESET_ALL}')
        time.sleep(0.5)
    else:
        time.sleep(0.5)
        print(f'{Fore.LIGHTYELLOW_EX}     >> O {ataqueNome} Não Houve Crítico!{Style.RESET_ALL}')
        time.sleep(0.5)

    dano = ataqueDano * ataqueCritico - defesaForca * defesaCritico

    if dano > 0:
        time.sleep(0.5)
        print(f'{Fore.LIGHTYELLOW_EX}     >> O {defesaNome} Sofreu Um Dano De {Style.RESET_ALL}{Fore.LIGHTRED_EX}{dano}{Style.RESET_ALL}')
        time.sleep(0.5)
        defesaHp = defesaHp - dano
    else:
        time.sleep(0.5)
        print(f'{Fore.LIGHTYELLOW_EX}     >> O {defesaNome} Não Sofreu Dano!{Style.RESET_ALL}')
        time.sleep(0.5)

    if defesaHp <= 0:
        time.sleep(0.5)
        print(f'{Fore.LIGHTRED_EX}     >> O {defesaNome} Morreu!{Style.RESET_ALL}{Style.RESET_ALL}')
        time.sleep(0.5)
        return 0, False # Defensor Morreu
    else:
        return defesaHp, True # Defensor Está Vivo


# Função Para Obter Uma Poção:
def obterPocao():
    chance = random.random()
    if chance <= 0.2:
        time.sleep(0.5)
        print(f'{Fore.LIGHTGREEN_EX}     >> Você Ganhou Uma Poção!{Style.RESET_ALL}')
        time.sleep(0.5)
        return 'Poção'
    else:
        return None
    
# Função Para Usar Item:
def usarItem(playerInv, playerHp):
    if not playerInv:  # Inventário Vazio
        time.sleep(0.5)
        print(f'{Fore.LIGHTRED_EX}     >> Seu Inventário Está Vazio!\n{Style.RESET_ALL}')
        time.sleep(0.5)
    else:
        time.sleep(0.5)
        print(f'{Fore.LIGHTMAGENTA_EX}     >> Inventário:')
        time.sleep(0.5)
        for index, item in enumerate(playerInv):
            print(f"        {index + 1}. {item}")
        time.sleep(0.5)
        opcaoItem = int(input(f'     >> Escolha o Item ou 0 Para Cancelar:'))
        print(f'\n{Style.RESET_ALL}')
        time.sleep(0.5)
        if opcaoItem == 0:
            print('\n')
        else:
            itemEscolhido = playerInv[opcaoItem - 1]
            if itemEscolhido == 'Poção':
                time.sleep(0.5)
                print(f'{Fore.LIGHTGREEN_EX}     >> Você Usou Uma Poção!')
                time.sleep(0.5)
                if player['hp'] <= player['hpMax'] - 20:
                    playerHp += 20
                    time.sleep(0.5)
                print(f'     >> Seu HP Agora É {playerHp}\n{Style.RESET_ALL}')
                time.sleep(0.5)
                playerInv.pop(opcaoItem - 1)
            else:
                time.sleep(0.5)
                print(f'{Fore.LIGHTRED_EX}     >> Item Inválido!\n{Style.RESET_ALL}')
                time.sleep(0.5)
    return playerHp, playerInv


#Level Up
def levelUp():
    if player['exp'] >= player['expMax']:
        player['lv'] += 1
        player['exp'] -= player['expMax']
        player['expMax'] = player['expMax'] + (5 * player['lv'])
        player['hpMax'] += 25
        player['hp'] = player['hpMax']
        player['dano'] = player ['dano'] + (2 * player['lv'])
        print(f'{Fore.LIGHTGREEN_EX}     >> Level Up{Style.RESET_ALL}')


#Opção Fugir(2)
def run(playerNome):
    run = random.choice([True, False])
    if run:
        time.sleep(0.5)
        print(f'{Fore.LIGHTGREEN_EX}     >> {playerNome} Fugiu Com Sucesso!\n{Style.RESET_ALL}')
        time.sleep(0.5)
        return True  # Fugiu Com Sucesso
    else:
        time.sleep(0.5)
        print(f'{Fore.LIGHTRED_EX}     >> {playerNome} Não Conseguiu Escapar!\n{Style.RESET_ALL}')
        time.sleep(0.5)
        return False  # Não Conseguiu Fugir
        

# Função Para Exibir Game Over
def gameOver():
    time.sleep(0.5)
    print(f'{Fore.LIGHTMAGENTA_EX}     >> O Jogo Acabou, Obrigado Por Jogar!\n{Style.RESET_ALL}')
    time.sleep(0.5)
    exit(1)


def salvarJogo():
    with open('player.json', 'w', encoding='utf-8') as f:
    # Escreve o Dicionário No Arquivo Como JSON:
        jogador = json.dump(player, f, indent=4) # indent=4 Para Formatação Legível
        time.sleep(0.5)
        print(f'{Fore.LIGHTGREEN_EX}     >> Salvo Com Sucesso!\n{Style.RESET_ALL}')
        time.sleep(0.5)


# Função Principal Do Jogo:
def main():
    mostrarTitulo()
    criarJogo()
    print("\n")
    playerEnfrentandoMonstro = False
    npcVivo = False

    while True:
        if not playerEnfrentandoMonstro and not npcVivo:
            npc = sortearMonstro(player['lv'])
            time.sleep(1)
            print(f'{Fore.LIGHTRED_EX}\n     >> Um {npc['nome']} | HP: {npc['hp']} | LV: {npc['lv']} Apareceu!{Style.RESET_ALL}\n')
            time.sleep(1)
            playerEnfrentandoMonstro = True
            npcVivo = True
        else:
            time.sleep(1)
            print(f'{Fore.LIGHTRED_EX}     >> Você Está Enfrentando: {npc['nome']} | HP: {npc['hp']} | DANO: {npc['dano']} | LV: {npc['lv']} | EXP: {npc['exp']}\n{Style.RESET_ALL}')
            time.sleep(1)
            print(f'{Fore.LIGHTGREEN_EX}     >> Seu HP: {player['hp']}/{player['hpMax']} | DANO: {player['dano']} | LV: {player['lv']} | EXP: {player['exp']}\n{Style.RESET_ALL}')
            time.sleep(1)

        print(f'{Fore.LIGHTMAGENTA_EX}     == Menu de Ações ==')
        time.sleep(0.5)
        print(f'     >> 1. Atacar')
        time.sleep(0.5)
        print(f'     >> 2. Usar Item')
        time.sleep(0.5)
        print(f'     >> 3. Fugir')
        time.sleep(0.5)
        print(f'     >> 4. Visualizar Status')
        time.sleep(0.5)
        print(f'     >> 5. Sair do Jogo')
        time.sleep(0.5)
        print(f'     >> 6. Salvar Jogo')
        time.sleep(0.5)
        opcao = int(input(f'     >> '))
        print(f'\n{Style.RESET_ALL}')
        time.sleep(0.5)

        if opcao == 1:
            print('\n')
            # Jogador Ataca o Monstro:
            npc['hp'], npcVivo = ataque(player['nome'], player['dano'], npc['nome'], npc['hp'], npc['dano'])
            print('\n')
            if npcVivo:
                # Monstro Ataca o Player:
                player['hp'], playerVivo = ataque(npc['nome'], npc['dano'], player['nome'],player['hp'],player['dano'])
                print('\n')
                if not playerVivo:
                    arqDelete = Path("player.json")
                    arqDelete.unlink(missing_ok=True)
                    gameOver()
            else:
                # Jogador Ganhou Experiência:
                time.sleep(0.5)
                player['exp'] += npc['exp']
                print(f'{Fore.LIGHTGREEN_EX}     >> Você Ganhou {npc['exp']} XP!{Style.RESET_ALL}')
                time.sleep(0.5)
                levelUp()
                # Pode ganhar Item:
                pocao = obterPocao()
                if pocao is not None:
                    player['inv'].append(pocao)
                playerEnfrentandoMonstro = False
                continue
        elif opcao == 2:
            # Jogador Abre o Inv:
            player['hp'], player['inv'] = usarItem(player['inv'],player['hp'])
            continue
        elif opcao == 3:
            # Jogador Tenta Fugir:
            fugiu = run(player['nome'])
            if fugiu:
                playerEnfrentandoMonstro = False
                npcVivo = False
                continue
            else:
                # Monstro Ataca o Player:
                player['hp'], playerVivo = ataque(npc['nome'], npc['dano'], player['nome'],player['hp'],player['dano'])
                print('\n')
                if not playerVivo:
                    arqDelete = Path("player.json")
                    arqDelete.unlink(missing_ok=True)
                    gameOver()
        elif opcao == 4:
            # Jogador Ver Status:
            exibirPlayer()
            continue
        elif opcao == 5:
            # Jogador Sai do Jogo:
            gameOver()
        elif opcao == 6:
            # Jogador Salva Jogo:
            salvarJogo()
        else:
            time.sleep(0.5)
            print(f'{Fore.LIGHTRED_EX}     >> Opção Inválida!\n{Style.RESET_ALL}')
            time.sleep(0.5)
            continue

if __name__ == "__main__":
    main()