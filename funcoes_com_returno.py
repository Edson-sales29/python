#Crie uma função chamada dobro(numero)
#Ela deve receber um número como parâmetro
#Calcular o dobro desse número
#Retornar o resultado usando return
#Fora da função, pegue um número do usuário com input(), chame a função, e imprima o resultado##
def dobro (numero):
    return numero * 2

n=int(input('digite um nmero: '))
resultado = dobro (n)
print(f'o dobro de {n} é: {resultado}')