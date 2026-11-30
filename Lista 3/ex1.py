def cadastrar_numeros():
    n = int(input("Quantos números você deseja cadastrar? "))

    numeros = []

    for i in range(n):
        numero = int(input("Digite um número: "))
        numeros.append(numero)

    maior = numeros[0]
    menor = numeros[0]
    soma = 0
    pares = 0

    for numero in numeros:
        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero

        soma = soma + numero

        if numero % 2 == 0:
            pares = pares + 1

    media = soma / len(numeros)

    print("Maior valor:", maior)
    print("Menor valor:", menor)
    print("Média:", media)
    print("Quantidade de números pares:", pares)


cadastrar_numeros()