def cliente_existe(codigo):
    arquivo = open("clientes.txt", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas[1:]:
        dados = linha.strip().split(";")

        if dados[0] == codigo:
            return True

    return False


def cadastrar_recebimento():
    codigo = input("Digite o código do cliente: ")

    if cliente_existe(codigo) == False:
        print("Cliente não cadastrado.")
        return

    numero = input("Digite o número do documento: ")
    valor = input("Digite o valor do documento: ")
    data_emissao = input("Digite a data de emissão: ")
    data_vencimento = input("Digite a data de vencimento: ")

    arquivo = open("recebimentos.txt", "a")
    arquivo.write(numero + ";" + valor + ";" + data_emissao + ";" + data_vencimento + ";" + codigo + "\n")
    arquivo.close()

    print("Recebimento cadastrado com sucesso.")


cadastrar_recebimento()