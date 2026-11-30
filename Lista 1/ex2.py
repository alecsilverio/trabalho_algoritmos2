def deslocar_direita(lista, n):
    nova_lista = []

    if len(lista) == 0:
        return nova_lista

    n = n % len(lista)

    for i in range(len(lista) - n, len(lista)):
        nova_lista.append(lista[i])

    for i in range(0, len(lista) - n):
        nova_lista.append(lista[i])

    return nova_lista


lista = [1, 2, 3, 4, 5]
n = 2

print(deslocar_direita(lista, n))