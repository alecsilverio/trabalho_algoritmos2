def cadastrar_cliente():
    codigo = input("Digite o código do cliente: ")
    nome = input("Digite o nome: ")
    endereco = input("Digite o endereço: ")
    telefone = input("Digite o telefone: ")

    arquivo = open("clientes.txt", "a")
    arquivo.write(codigo + ";" + nome + ";" + endereco + ";" + telefone + "\n")
    arquivo.close()

    print("Cliente cadastrado com sucesso.")


cadastrar_cliente()