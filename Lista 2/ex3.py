def calcular_compra(carrinho):
    valor_total = 0
    item_mais_caro = None

    for item in carrinho:
        codigo = item[0]
        quantidade = item[1]
        preco = item[2]

        valor_item = quantidade * preco
        valor_total = valor_total + valor_item

        if item_mais_caro == None or valor_item > item_mais_caro[1]:
            item_mais_caro = (codigo, valor_item)

    return valor_total, item_mais_caro

carrinho = [
    (101, 2, 10.50),
    (102, 1, 35.00),
    (103, 3, 5.25)
]

total, item_caro = calcular_compra(carrinho)

print("Valor total da compra: R$", round(total, 2))
print("Produto mais caro:", item_caro[0])
print("Valor do produto mais caro: R$", round(item_caro[1], 2))