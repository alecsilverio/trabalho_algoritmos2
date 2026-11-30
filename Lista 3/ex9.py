produtos = []
quantidades = []

while True:
    print("1 - Cadastrar Produto")
    print("2 - Listar Estoque")
    print("3 - Atualizar Quantidade")
    print("4 - Excluir Produto")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        nome = input("Digite o nome do produto: ")
        quantidade = int(input("Digite a quantidade: "))

        produtos.append(nome)
        quantidades.append(quantidade)

        print("Produto cadastrado.")

    elif opcao == 2:
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            for i in range(len(produtos)):
                print(i, "-", produtos[i], "-", quantidades[i])

    elif opcao == 3:
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            indice = int(input("Digite o índice do produto: "))

            if indice >= 0 and indice < len(produtos):
                quantidade = int(input("Digite a nova quantidade: "))
                quantidades[indice] = quantidade

                print("Quantidade atualizada.")
            else:
                print("Índice inválido.")

    elif opcao == 4:
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            indice = int(input("Digite o índice do produto: "))

            if indice >= 0 and indice < len(produtos):
                produtos.pop(indice)
                quantidades.pop(indice)

                print("Produto excluído.")
            else:
                print("Índice inválido.")

    elif opcao == 5:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")