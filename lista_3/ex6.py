def ler_matriz():
    matriz = []

    for i in range(3):
        linha = []

        for j in range(3):
            valor = int(input(f"Digite o valor da linha {i} e coluna {j}: "))
            linha.append(valor)

        matriz.append(linha)

    return matriz


def mostrar_matriz(matriz):
    for linha in matriz:
        print(linha)


matriz = ler_matriz()

print("Matriz:")
mostrar_matriz(matriz)

print("Diagonal principal:")

for i in range(3):
    print(matriz[i][i])

print("Diagonal secundária:")

for i in range(3):
    print(matriz[i][2 - i])