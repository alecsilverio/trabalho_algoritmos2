def processar_pixels(pixels):
    novas_cores = []
    pixels_pretos = 0

    for pixel in pixels:
        r = pixel[0]
        g = pixel[1]
        b = pixel[2]

        media = (r + g + b) // 3

        novas_cores.append(media)

        if r == 0 and g == 0 and b == 0:
            pixels_pretos = pixels_pretos + 1

    return novas_cores, pixels_pretos

pixels = [
    (255, 255, 255),
    (0, 0, 0),
    (100, 100, 100),
    (0, 0, 0),
    (200, 50, 50)
]

imagem_processada, pretos = processar_pixels(pixels)

print("Imagem processada:", imagem_processada)
print("Quantidade de pixels pretos:", pretos)