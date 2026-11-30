def analisar_turbulencia(altitudes):
    maior_queda = 0
    turbulencia_severa = False

    for i in range(1, len(altitudes)):
        queda = altitudes[i - 1] - altitudes[i]

        if queda > maior_queda:
            maior_queda = queda

        if queda > 500:
            turbulencia_severa = True

    return turbulencia_severa, maior_queda


altitudes = [1000, 950, 800, 300, 400]

turbulencia, maior_queda = analisar_turbulencia(altitudes)

print("Turbulência severa:", turbulencia)
print("Maior queda em um minuto:", maior_queda)
