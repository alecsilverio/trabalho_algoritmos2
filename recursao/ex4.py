def mdc(a, b):
    if b == 0:
        return a

    return mdc(b, a % b)


numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

print("MDC:", mdc(numero1, numero2))