#exercicios Desafio: Calculadora de notas com resultados
nota1=float(input('digite a primeira nota: ', ))
nota2=float(input('digite a segunda nota: ', ))
#calcule a media?
media=nota1+nota2/2
print('media: ', media,)
#condicoes:
if media>=7:
    print('Aprovado')
elif media>=5:
    print('Recuperacao')
else:
    print('Reprovado')

