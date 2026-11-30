alunos = {}


def adicionar_aluno():
    nome = input("Digite o nome do aluno: ")

    if nome in alunos:
        print("Este aluno já está cadastrado.")
        return

    notas = []

    for i in range(4):
        nota = float(input(f"Digite a nota {i + 1}: "))
        notas.append(nota)

    alunos[nome] = notas

    print("Aluno cadastrado com sucesso.")


def remover_aluno():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    nome = input("Digite o nome do aluno que deseja remover: ")

    if nome in alunos:
        del alunos[nome]
        print("Aluno removido com sucesso.")
    else:
        print("Aluno não encontrado.")


def calcular_media(notas):
    soma = 0

    for nota in notas:
        soma = soma + nota

    media = soma / len(notas)

    return media


def mostrar_medias():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    for nome in alunos:
        media = calcular_media(alunos[nome])

        print(nome, "- média:", round(media, 2))


def aluno_maior_media():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    maior_nome = ""
    maior_media = -1

    for nome in alunos:
        media = calcular_media(alunos[nome])

        if media > maior_media:
            maior_media = media
            maior_nome = nome

    print("Aluno com a maior média:", maior_nome)
    print("Média:", round(maior_media, 2))


def exibir_alunos():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    for nome in alunos:
        notas = alunos[nome]
        media = calcular_media(notas)

        print("Nome:", nome)
        print("Notas:", notas)
        print("Média:", round(media, 2))
        print("--------------------")


while True:
    print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
    print("1 - Adicionar aluno")
    print("2 - Remover aluno")
    print("3 - Calcular média de todos os alunos")
    print("4 - Identificar aluno com maior média")
    print("5 - Exibir todos os alunos")
    print("6 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        adicionar_aluno()

    elif opcao == 2:
        remover_aluno()

    elif opcao == 3:
        mostrar_medias()

    elif opcao == 4:
        aluno_maior_media()

    elif opcao == 5:
        exibir_alunos()

    elif opcao == 6:
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")