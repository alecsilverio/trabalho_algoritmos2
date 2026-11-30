import os

def criar_arquivo():
    if os.path.exists("produtos.csv") == False:
        arquivo = open("produtos.csv", "w")
        arquivo.write("codigo;descricao;preco\n")
        arquivo.close()


def codigo_existe(codigo):
    arquivo = open("produtos.csv", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas[1:]:
        dados = linha.strip().split(";")

        if dados[0] == codigo:
            return True

    return False


def cadastrar_produto():
    codigo = input("Digite o código do produto: ")

    if codigo_existe(codigo) == True:
        print("Este código já está cadastrado.")
        return

    descricao = input("Digite a descrição: ")
    preco = input("Digite o preço: ")

    arquivo = open("produtos.csv", "a")
    arquivo.write(codigo + ";" + descricao + ";" + preco + "\n")
    arquivo.close()

    print("Produto cadastrado com sucesso.")


def listar_produtos():
    arquivo = open("produtos.csv", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas[1:]:
        dados = linha.strip().split(";")

        print("Código:", dados[0])
        print("Descrição:", dados[1])
        print("Preço:", dados[2])
        print("--------------------")


def buscar_produto():
    codigo = input("Digite o código do produto: ")

    if codigo_existe(codigo) == False:
        print("Produto não encontrado.")
        return

    arquivo = open("produtos.csv", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas[1:]:
        dados = linha.strip().split(";")

        if dados[0] == codigo:
            print("Código:", dados[0])
            print("Descrição:", dados[1])
            print("Preço:", dados[2])


def alterar_produto():
    codigo = input("Digite o código do produto que deseja alterar: ")

    if codigo_existe(codigo) == False:
        print("Produto não encontrado.")
        return

    arquivo = open("produtos.csv", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    novas_linhas = []

    for linha in linhas:
        dados = linha.strip().split(";")

        if dados[0] == codigo:
            descricao = input("Digite a nova descrição: ")
            preco = input("Digite o novo preço: ")

            nova_linha = codigo + ";" + descricao + ";" + preco + "\n"
            novas_linhas.append(nova_linha)

        else:
            novas_linhas.append(linha)

    arquivo = open("produtos.csv", "w")
    arquivo.writelines(novas_linhas)
    arquivo.close()

    print("Produto alterado com sucesso.")


def excluir_produto():
    codigo = input("Digite o código do produto que deseja excluir: ")

    if codigo_existe(codigo) == False:
        print("Produto não encontrado.")
        return

    arquivo = open("produtos.csv", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    novas_linhas = []

    for linha in linhas:
        dados = linha.strip().split(";")

        if dados[0] != codigo:
            novas_linhas.append(linha)

    arquivo = open("produtos.csv", "w")
    arquivo.writelines(novas_linhas)
    arquivo.close()

    print("Produto excluído com sucesso.")


criar_arquivo()

while True:
    print("\n===== GERENCIADOR DE PRODUTOS =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Alterar produto")
    print("5 - Excluir produto")
    print("6 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        cadastrar_produto()

    elif opcao == 2:
        listar_produtos()

    elif opcao == 3:
        buscar_produto()

    elif opcao == 4:
        alterar_produto()

    elif opcao == 5:
        excluir_produto()

    elif opcao == 6:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")