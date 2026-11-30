def verificar_sensores(sensores):
    sensores_em_alerta = []
    maior_temperatura = sensores[0][1]
    menor_umidade = sensores[0][2]

    for sensor in sensores:
        id_sensor = sensor[0]
        temperatura = sensor[1]
        umidade = sensor[2]

        if temperatura > maior_temperatura:
            maior_temperatura = temperatura

        if umidade < menor_umidade:
            menor_umidade = umidade

        if temperatura > 35 or umidade < 20:
            sensores_em_alerta.append(id_sensor)

    return sensores_em_alerta, (maior_temperatura, menor_umidade)

sensores = [
    (1, 30, 50),
    (2, 40, 60),
    (3, 25, 10),
    (4, 28, 45)
]

alerta, picos = verificar_sensores(sensores)

print("Sensores em alerta:", alerta)
print("Maior temperatura:", picos[0])
print("Menor umidade:", picos[1])