from repositories.livro_repositorio import LivroRepository

repo = LivroRepository()
lista_dic = repo.carregar_dados()  # pega os dicts do JSON
lista_livros = repo.listar_livros(lista_dic)  # transforma em objetos Livro

for livro in lista_livros:
    print(livro)
