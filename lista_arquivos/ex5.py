def alterar_cliente():
    codigo = input("Digite o código do cliente que deseja alterar: ")

    arquivo = open("clientes.txt", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    novas_linhas = []
    encontrado = False

    for linha in linhas:
        dados = linha.strip().split(";")

        if dados[0] == codigo:
            encontrado = True

            nome = input("Digite o novo nome: ")
            endereco = input("Digite o novo endereço: ")
            telefone = input("Digite o novo telefone: ")

            nova_linha = codigo + ";" + nome + ";" + endereco + ";" + telefone + "\n"
            novas_linhas.append(nova_linha)

        else:
            novas_linhas.append(linha)

    if encontrado == False:
        print("Cliente não encontrado.")
        return

    arquivo = open("clientes.txt", "w")
    arquivo.writelines(novas_linhas)
    arquivo.close()

    print("Cliente alterado com sucesso.")


alterar_cliente()