def criar_arquivo():
    arquivo = open("alunos.txt", "w")
    arquivo.write("numero;nome;nota1;nota2\n")
    arquivo.close()

    print("Arquivo criado com sucesso.")


def incluir_alunos():
    while True:
        numero = input("Digite o número do aluno: ")
        nome = input("Digite o nome do aluno: ")
        nota1 = input("Digite a nota 1: ")
        nota2 = input("Digite a nota 2: ")

        arquivo = open("alunos.txt", "a")
        arquivo.write(numero + ";" + nome + ";" + nota1 + ";" + nota2 + "\n")
        arquivo.close()

        continuar = input("Deseja cadastrar outro aluno? (s/n): ")

        if continuar == "n":
            break

    arquivo = open("alunos.txt", "r")
    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas[1:]:
        dados = linha.strip().split(";")

        nota1 = float(dados[2])
        nota2 = float(dados[3])

        media = (nota1 + nota2) / 2

        print("Número:", dados[0])
        print("Nome:", dados[1])
        print("Notas:", nota1, "e", nota2)
        print("Média:", media)
        print("--------------------")


while True:
    print("1 - Criar")
    print("2 - Incluir")
    print("3 - Sair")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        criar_arquivo()

    elif opcao == 2:
        incluir_alunos()

    elif opcao == 3:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")