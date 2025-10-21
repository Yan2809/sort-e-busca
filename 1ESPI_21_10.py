'''
def selection_sort(lista):
    numeros_ordenados = []
    while lista:
        local_menor = indice_menor(numeros)

        numeros_ordenados.append(numeros[local_menor])
        numeros.pop(local_menor)
    return numeros_ordenados

ordenacao = selection_sort(numeros)
print(numeros)
print(ordenacao)


def indice_menor(lista):
    indice = 0
    for i in range(len(lista)):
        if lista[i] < lista[indice]:
            indice = i
    return indice

def selection_sort(lista):
    for i in range(len(lista)):
        local_menor = indice_menor(lista[i:]) + i

        aux = lista[i]
        lista[i] = lista[local_menor]
        lista[local_menor] = aux

        print(lista)
    return


numeros = [7, 4, 8,1, 5, 2, 3, 6,0]


for i in range(len(numeros) - 1):
    trocas = 0
    for j in range(len(numeros) - 1 - i):
        if numeros[j+1] < numeros[j]:
            aux = numeros[j]
            numeros[j] = numeros[j+1]
            numeros[j+1] = aux
            trocas+=1
    if trocas==0:
        break
print(numeros)
'''

#Raiz Binária
inicio = 0
fim = 25
num = 25

while True:
    chute = (inicio + fim)/2
    if chute**2 > num:
        fim = chute
    else:
        inicio = chute

    if abs(chute**2-num) < 0.01:
        break

print(chute)