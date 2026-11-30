def controle_qualidade(pesos, peso_minimo, peso_maximo):
    aprovados = []
    descartados = []

    for peso in pesos:
        if peso >= peso_minimo and peso <= peso_maximo:
            aprovados.append(peso)

        else:
            descartados.append(peso)

    porcentagem_perda = len(descartados) / len(pesos) * 100

    return aprovados, descartados, porcentagem_perda


pesos = [100, 150, 180, 220, 250, 300]
peso_minimo = 150
peso_maximo = 250

aprovados, descartados, perda = controle_qualidade(pesos, peso_minimo, peso_maximo)

print("Aprovados:", aprovados)
print("Descartados:", descartados)
print("Porcentagem de perda:", perda)