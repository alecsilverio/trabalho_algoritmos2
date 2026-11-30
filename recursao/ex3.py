def contagem_regressiva(n):
    if n == 0:
        return

    print(n)

    contagem_regressiva(n - 1)


numero = int(input("Digite um número: "))

contagem_regressiva(numero)
