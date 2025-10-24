#import random → importa o módulo que gera números aleatórios.
#random.randint(1, 10) → escolhe um número aleatório de 1 a 10.
#while True: → cria um loop infinito (só para quando acertar).
#break → sai do loop quando o número for acertado.
import random
numero_secreto=random.randint(1, 10)
tentativas=0
limites=4
print('jogo: adivinhe o jogo (com dicas).')
print('adivinhe o numero de 1 a 10 . vc tem 4 tentativas.')
while tentativas<limites:
    chute=int(input('digite seu palpite: '))
    tentativas+-1
    if chute==numero_secreto:
        print(f'parabens vc acertou em {tentativas} tentativas.')
        break
    elif chute<numero_secreto:
        print('dica: o numero e maior.')
    else:
        print('dica: o numero e menor.')
        print(f'tentativas restantes {limites-tentativas}')

if tentativas==limites and chute != numero_secreto:
    print(f'vc perdeu! o numero era {numero_secreto}.')