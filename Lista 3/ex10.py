import numpy as np

notas = np.array([
    [5.0, 7.5, 6.0],
    [8.0, 9.0, 4.0],
    [3.5, 5.0, 6.5],
    [7.0, 6.0, 8.5]
])

medias = notas.mean(axis=1)

print("Média final de cada aluno:")
print(medias)

medias_avaliacoes = notas.mean(axis=0)
melhor_avaliacao = np.argmax(medias_avaliacoes)

print("Avaliação com maior média geral:", melhor_avaliacao)

notas[notas < 6.0] = 6.0

print("Notas após reajuste:")
print(notas)

notas = np.delete(notas, 2, axis=1)

print("Notas sem a última coluna:")
print(notas)