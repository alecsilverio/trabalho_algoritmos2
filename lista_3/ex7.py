def transpor_matriz(matriz):
    transposta = []

    for j in range(len(matriz[0])):
        linha = []

        for i in range(len(matriz)):
            linha.append(matriz[i][j])

        transposta.append(linha)

    return transposta


matriz = [[1, 2], [3, 4], [5, 6]]

matriz[1][0] = 99

print("Matriz atualizada:", matriz)

transposta = transpor_matriz(matriz)

print("Matriz transposta:", transposta)