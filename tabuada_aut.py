numero=int(input('digite um numero para ver a tabuada:' ))
print(f'Tabuada do {numero}:')

for i in range(1, 11):
    resultado=numero*i
    print(f'\n{numero}*{i}={resultado}\n')

#obs:\n codigo especial serve para quebrar linhas .