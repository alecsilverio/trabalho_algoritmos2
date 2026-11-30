def verificar_colisao(obstaculos, jogador):
    quantidade_colisoes = 0

    jog_x = jogador[0]
    jog_y = jogador[1]
    jog_raio = jogador[2]

    for obstaculo in obstaculos:
        obs_x = obstaculo[0]
        obs_y = obstaculo[1]
        obs_raio = obstaculo[2]

        distancia = abs(jog_x - obs_x) + abs(jog_y - obs_y)

        if distancia < jog_raio + obs_raio:
            quantidade_colisoes = quantidade_colisoes + 1

    if quantidade_colisoes > 0:
        colidiu = True

    else:
        colidiu = False

    return colidiu, quantidade_colisoes

obstaculos = [
    (5, 5, 2),
    (8, 5, 2),
    (20, 20, 3)
]

jogador = (6, 5, 2)

colidiu, quantidade = verificar_colisao(obstaculos, jogador)

if colidiu == True:
    print("Impacto Detectado!")
else:
    print("Caminho Livre")

print("Quantidade de obstáculos atingidos:", quantidade)