#tabuada com funçao:
#1 Recebe um número como parâmetro
#2 Mostra a tabuada de 1 a 10 daquele número (usando for)

def tabuada(numero):
    for i in range(1, 11):
        print(f'\n {numero}x{i}={numero*i}\n')


numero=int(input('digite um numero para ver na tabuada: '))
tabuada(5)
tabuada(2)
tabuada(9)