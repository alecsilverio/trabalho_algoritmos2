numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

indices_pares = numeros[0::2]
impares = []

for numero in numeros:
    if numero % 2 != 0:
        impares.append(numero)

invertida = numeros[::-1]

print("Elementos nos índices pares:", indices_pares)
print("Números ímpares:", impares)
print("Lista invertida:", invertida)