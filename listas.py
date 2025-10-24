#Uma lista é como uma caixa com vários valores dentro.
#Exemplo: uma lista com nomes de frutas:
#frutas = ["maçã", "banana", "uva"]
#Você pode:
#Ver o que tem dentro
#Adicionar coisas
#Remover
#Contar
#Acessar pelo número da posição (índice)
nomes=['ana ', 'carlos','joao']
print(nomes[0])
print (len(nomes)) #len= qtos tem na lista = 3 nomes

nomes.append('maria') #add maria a lista

print(nomes) #print['ana ', 'carlos', 'joao', 'maria']

nomes.remove('joao') #remove=remover joao da lista

print(nomes)
