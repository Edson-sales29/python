
#import random → importa o módulo que gera números aleatórios.
#random.randint(1, 10) → escolhe um número aleatório de 1 a 10.
#while True: → cria um loop infinito (só para quando acertar).
#break → sai do loop quando o número for acertado.
import random
num_secreto=random.randint(1, 10)
tentativa= 0

print('bem vindo ao jogo: adivinhe o numero! ')
print('tente adivinhar o numero de 1 a 10.')

while True:
    chute=int(input('seu palpite: '))
    tentativa +=1
    if chute == num_secreto:
        print(f'parabens!! vc acertou em {tentativa} , tentativas.')
        break
    else:
        print(' Errado!! tente novamente.')
#        