import random # importa para que o codigo a baixo funcione

def guess(x): # define o x para o "limite"
    random_number = random.randint(1, x) # pega de 1 ao x que é o limite final
    Tentativas = 0 # quantidade inicial de tentativas

    while True: # estrutura de se
        tentativa = int(input(f'De 1 a {x} qual é o certo !: ')) # emite uma pergunta ao jogador

        if tentativa < random_number: # se o numero for menor que o numero sortiado
            Tentativas += 1 # aumenta uma tentativa
            print('Desculpe, vamos denovo. Baixo') # imprime que e mais baixo sendo maior que o numero digitado
            print(f'Pontuação atual: {tentativa}') # mostra as tentativas atuais
        elif tentativa > random_number:
            Tentativas += 1 # aumenta uma tentativa
            print('Desculpe, vamos denovo. Alto') # imprime que e mais alto sendo menor que o numero digitado
            print(f'Pontuação atual: {tentativa}') # mostra as tentativas atuais
        else:
            tentativa = f"{tentativa}" # se o numero digitado for igual ao numero sortiado
            print(f'Eba parbêns você conseguiu acertar o numero {random_number} correto') # imprime que você acertou o numero
            print(f'Pontuação final: {tentativa} pontos') # mostra quantas tentativas foram feitas ate chegar ao numero sortiado
            break

guess(100) # quantidade final do de 1 a x de acordo com o que foi definido no inicio do codigo