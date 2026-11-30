import numpy as np

array = np.arange(10, 51, 5)

quadrados = array ** 2

maiores_que_500 = quadrados[quadrados > 500]

print("Array original:", array)
print("Array ao quadrado:", quadrados)
print("Valores maiores que 500:", maiores_que_500)