#Peça para o usuário digitar 5 números, um por um
#Guarde esses números numa lista
#Crie uma função chamada verificar_paridade(lista) que:
#Recebe a lista
#Percorre ela com for
#Diz se cada número é par ou ímpar

def verificar_paridade(lista):
    for numero in lista:
        if numero % 2 == 0:
            print (f'o numero {numero} é par')
        else:
            print(f'o numero {numero} é impar')
#criar lista e preencher com input:
numeros=[]
for i in range(5):
    n=int(input('digite o numero: '))
    numeros.append(n)
#chamar a função:
verificar_paridade(numeros)
