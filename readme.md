##  ByJoaoLucas | Descrição do RPG

Repositório para Armazenar um RPG em Python,Utilizando uma Máquina Virtual, Projeto Designado no 1º Período do Curso de Sistemas de Informação, Cadeira Acadêmica de Introdução à Programação. Futuramente, Haverá Modificações e Atualizações!  


## 📕 | Menu

No RPG Consiste Dois Menus, o **Principal** e de **Ações**, o Primeiro Analisar se o Player: **1. Deseja Continuar um Jogo** ou **2. Criar um Novo Jogo**, Caso não Tenha Save, o Player Tera que Criar um Novo Player, e Inserir o Nickname do Jogador. No Segundo, esse Menu Existe 6 Opções, são elas: 

1. **Atacar** - O Player Ataca o Monstro e Vice-versa, se o Player Matar, Ele Ganha Xp e Itens, se o Player Morrer, Ele Perde Tudo até o Save;  
2. **Inventário** - Itens Coletados Através das Mortes dos Monstros; 
3. **Fugir** - Caso Tenha um Monstro Forte Demais do que o Player, Ele Pode Fugir ou Não, Podendo Fugir com Sucesso ou Sendo um Fracasso a Fuga; 
4. **Olhar Status** - O Status Possui Tudo do Player: Level,Xp,Inventário, Dano, Vida; 
5. **Sair do Jogo** - Caso o Player Saia Sem Salvar, Ele Perde Tudo; 
6. **Salvar Jogo** - Salva Seu Jogo Atual, Mas o Player não Sai do Jogo. 

## 📘 | Batalhas

No RPG os Batalhas são por Turnos, ou Seja, o Player Ataca o Monstro e o Monstro Ataca o Player, Caso Esteja Vivo. Os Monstros são Gerados Aleatoriamente, Através da Biblioteca Random e de Acordo com o Nível do Jogador. **Como Funcionar    o Ataque e Defesa do Player e Monstro?** Simples, Utiliza Random Também, Além do Dano Base do Jogador e do Monstro, Ele Conseguem Obter Crítico, Caso o Dano do Atacante Seja Maior que o Dano da Defensor, Ele Toma Dano. Assim, se o Player Matar o Monstro, Ele Ganha Xp e Talvez(20%) Obter Poção(+20), Por Enquanto é Único Item. Mas se o Player Morrer, Ele Literalmente **Perde Tudo**.

## 📗 | Bibliotecas

São Elas:
1. **random** - Aleatorialização de Ataque, Chance de Crítico, de Chance de Obter Itens, de Surgir Monstro, de Fugir Com Sucesso e Fracasso;
2. **json** - Utilizado para Salvar, Ler e Escrever o Save do Player;
3. **Path** - Especificadamente Usado Para Deletar o Save do Player, Caso Ele Morra;
4. **time** - Delay Nos Inputs e Outputs do RPG;
5. **colorama** - Mudar A Cor Dos Inputs e Outputs.

## 📙 | Funções

1. **mostrarTitulo()** - Literalmente Mostra o Título;
2. **criarJogo()** - Criar o Player, e Se Ele Deseja Criar Novo Jogo ou Continuar o Jogo;
3. **sortearMonstro(lvJogador):** - Sorteia um Monstro de Acordo com o Nível do Player;
4. **exibirMonstro(npc)** - Exibir Perfil do Monstro (Não Incrementado);
5. **exibirPlayer()** - Exibir Perfil de Jogador;
6. **ataque(ataqueNome, ataqueDano, defesaNome, defesaHp, defesaForca)** - Mecanismo de Ataque e Deseja, Onde o Player Ataca e o Monstro Defende e Vice-Versa;
7. **obterPocao()** - Chance de Obter Poção ao Matar Monstro;
8. **usarItem(playerInv, playerHp)** - Usar Item, no Caso so Há Poções, Então Se Há Ele Cura o Player e Some do Inventário;
9. **levelUp()** - Up de Nível, Recupera a 100% da Vida, Aumenta o Dano e a Vida Máxima, Mas Aumentar o XpMAX do Próximo Nível;
10. **run(playerNome)** - Ação de Fugir ou Não com Sucesso;
11. **gameOver()** - Final de Jogo;
12. **salvarJogo()** - Save do Jogo Atual;
13. **main** - Função Principal do Jogo para Rodar o RPG;

## 📚 | Inspirações e Redes Sociais

-[Instragam](https://www.instagram.com/joaolucas.dev)

-[LinkedIn](https://www.linkedin.com/in/byjoaolucas/)

-[Python do ZERO ao JOGO DE RPG](https://www.youtube.com/watch?v=CS_Th38ADug)

-[Aprenda Python Criando um RPG | Projeto para Iniciantes](https://www.youtube.com/watch?v=uppYj4svNdw)