def media_movel(numeros, k):
    medias = []

    for i in range(len(numeros) - k + 1):
        soma = 0

        for j in range(i, i + k):
            soma = soma + numeros[j]

        media = soma / k
        medias.append(media)

    return medias


numeros = [1, 2, 3, 4, 5]
k = 2

print(media_movel(numeros, k))