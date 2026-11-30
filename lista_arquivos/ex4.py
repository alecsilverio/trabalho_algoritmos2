def excluir_cliente():
    codigo = input("Digite o código do cliente que deseja excluir: ")

    arquivo = open("clientes.txt", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    novas_linhas = []

    for linha in linhas:
        dados = linha.strip().split(";")

        if dados[0] != codigo:
            novas_linhas.append(linha)

    arquivo = open("clientes.txt", "w")
    arquivo.writelines(novas_linhas)
    arquivo.close()

    arquivo = open("recebimentos.txt", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    novos_recebimentos = []

    for linha in linhas:
        dados = linha.strip().split(";")

        if dados[4] != codigo:
            novos_recebimentos.append(linha)

    arquivo = open("recebimentos.txt", "w")
    arquivo.writelines(novos_recebimentos)
    arquivo.close()

    print("Cliente e recebimentos excluídos com sucesso.")


excluir_cliente()