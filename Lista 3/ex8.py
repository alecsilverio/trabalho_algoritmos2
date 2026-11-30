import numpy as np

matriz = np.random.randint(10, 100, size=(4, 4))

soma_linhas = matriz.sum(axis=1)
media_colunas = matriz.mean(axis=0)

nova_matriz = matriz.reshape(2, 8)

print("Matriz original:")
print(matriz)

print("Soma de cada linha:", soma_linhas)
print("Média de cada coluna:", media_colunas)

print("Nova matriz 2x8:")
print(nova_matriz)