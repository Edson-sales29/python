#Crie uma função chamada mostrar_tarefas(lista)
#Ela deve percorrer a lista e mostrar as tarefas numeradas, tipo:

def mostrar_tarefas(lista):
    for i in range(len(lista)):
        print(f'tarefa {i+1}:{lista[i]}')

#Fora da função, crie a lista de tarefas e chame a função passando a lista como argumento.
tarefas=['levantar','tomar_cafe','se_lavar','trabalhar']
mostrar_tarefas(tarefas)