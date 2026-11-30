def decodificar_sinais(bits):
    pacotes = 0
    indices = []

    for i in range(len(bits) - 2):
        if bits[i] == 1 and bits[i + 1] == 0 and bits[i + 2] == 0:
            pacotes = pacotes + 1
            indices.append(i)

    return pacotes, indices


bits = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0]

total, posicoes = decodificar_sinais(bits)

print("Total de pacotes válidos:", total)
print("Índices dos pacotes:", posicoes)
