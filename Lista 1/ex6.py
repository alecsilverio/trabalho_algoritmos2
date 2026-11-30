def alerta_manutencao(trajetos, limite):
    total = 0
    dia_ultrapassado = -1

    for i in range(len(trajetos)):
        total = total + trajetos[i]

        if total > limite and dia_ultrapassado == -1:
            dia_ultrapassado = i

    if dia_ultrapassado != -1:
        precisa_recolher = True

    else:
        precisa_recolher = False

    return total, dia_ultrapassado, precisa_recolher


trajetos = [100, 150, 200, 120]
limite = 400

total, dia, recolher = alerta_manutencao(trajetos, limite)

print("Quilometragem total:", total)
print("Dia em que o limite foi ultrapassado:", dia)
print("Precisa ser recolhido imediatamente:", recolher)