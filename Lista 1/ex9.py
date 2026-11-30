def dia_critico(escalas):
    maior_dia = 0

    for medico in escalas:
        for dia in medico:
            if dia > maior_dia:
                maior_dia = dia

    menor_cobertura = len(escalas)
    dia_menor = 0
    medicos_criticos = []

    for dia in range(1, maior_dia + 1):
        medicos_do_dia = []

        for i in range(len(escalas)):
            if dia in escalas[i]:
                medicos_do_dia.append(i)

        if len(medicos_do_dia) < menor_cobertura:
            menor_cobertura = len(medicos_do_dia)
            dia_menor = dia
            medicos_criticos = medicos_do_dia

    return dia_menor, medicos_criticos


escalas = [
    [1, 2, 3],
    [2, 3, 4],
    [1, 4],
    [3, 4]
]

dia, medicos = dia_critico(escalas)

print("Dia crítico:", dia)
print("Médicos disponíveis:", medicos)