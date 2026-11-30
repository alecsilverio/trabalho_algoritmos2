def apurar_votos(votos):
    contagem = []

    votos_brancos = 0

    for voto in votos:
        if voto == 0:
            votos_brancos = votos_brancos + 1

        else:
            encontrado = False

            for candidato in contagem:
                if candidato[0] == voto:
                    candidato[1] = candidato[1] + 1
                    encontrado = True

            if encontrado == False:
                contagem.append([voto, 1])

    vencedor = contagem[0][0]
    maior_votos = contagem[0][1]

    for candidato in contagem:
        if candidato[1] > maior_votos:
            maior_votos = candidato[1]
            vencedor = candidato[0]

    porcentagem_brancos = votos_brancos / len(votos) * 100

    return contagem, vencedor, porcentagem_brancos


votos = [1, 2, 1, 0, 3, 2, 1, 0, 3, 3]

resultado, vencedor, brancos = apurar_votos(votos)

print("Resultado:", resultado)
print("Vencedor:", vencedor)
print("Porcentagem de votos em branco:", brancos)