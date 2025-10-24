#O que é return?
#O return serve para a função devolver um valor.
#Ou seja, em vez de só imprimir algo na tela, ela calcula e devolve o resultado para quem chamou.
                  #Exemplo
def saudaçao (nome):
    print(f'faca o calculo com o comando return {nome}!!')
saudaçao('edson')
def somar(a, b):
    return a+b
resultado=somar(5, 3)
print('o resultado é:', resultado)


#Diferença entre print() e return:
#print():Mostra o valor na tela ,Só aparece no terminal

#return: Devolve o valor para o código, Pode ser guardado e reutilizado

