def filtrar_filmes(filmes, genero_alvo, nota_corte):
    filmes_aprovados = []
    filme_mais_antigo = None

    for filme in filmes:
        titulo = filme[0]
        ano = filme[1]
        genero = filme[2]
        avaliacao = filme[3]

        if genero == genero_alvo and avaliacao >= nota_corte:
            filmes_aprovados.append(titulo)

            if filme_mais_antigo == None or ano < filme_mais_antigo[1]:
                filme_mais_antigo = (titulo, ano)

    return filmes_aprovados, filme_mais_antigo

filmes = [
    ("Filme A", 2010, "Ação", 8.5),
    ("Filme B", 2020, "Comédia", 7.0),
    ("Filme C", 2005, "Ação", 9.0),
    ("Filme D", 2015, "Ação", 6.0)
]

genero_alvo = "Ação"
nota_corte = 7.0

aprovados, mais_antigo = filtrar_filmes(filmes, genero_alvo, nota_corte)

print("Filmes aprovados:", aprovados)
print("Filme mais antigo:", mais_antigo[0], "-", mais_antigo[1])