def quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivote = lista[0]
    izquierda = []
    derecha = []
    for i in range(1, len(lista)):
        if lista[i] < pivote:
            izquierda.append(lista[i])
        else:
            derecha.append(lista[i])
    return quicksort(izquierda) + [pivote] + quicksort(derecha)

numeros = [4, 54, 62, 6, 26, 545, 8]
listaOrdenada = quicksort(numeros)
print(listaOrdenada)