def concatenar_alternado(lista1, lista2):
    resultado = []

    menor = min(len(lista1), len(lista2))

    for i in range(menor):
        resultado.append(lista1[i])
        resultado.append(lista2[i])

    if len(lista1) > len(lista2):
        for i in range(menor, len(lista1)):
            resultado.append(lista1[i])

    else:
        for i in range(menor, len(lista2)):
            resultado.append(lista2[i])

    return resultado


lista1 = [1, 2, 3]
lista2 = [10, 20, 30, 40, 50]

print(concatenar_alternado(lista1, lista2))