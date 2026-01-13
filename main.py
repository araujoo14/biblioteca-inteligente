from repositories.livro_repositorio import LivroRepository

opcoes = {
    1 : 'Adicionar',
    2 : 'Listar',
    3 : 'Buscar',
    4 : 'Sair',
}

print('========== MENU ==========')
while True:
    try:
        print('---')
        print('Escolha uma opção')
        print('\n(1)Adicionar | (2)Listar | (3)Buscar | (4)sair\n')
        opcao = int(input('Opção: '))

        if opcao == 1:
            ...
        
        print('---')
    except ValueError:
        print('Digite apenas números!')

    








    # repo = LivroRepository()
    # lista_dic = repo.carregar_dados()
    # lista_livros = repo.listar_livros(lista_dic)

    # print("Lista de livros carregados:\n")
    # for livro in lista_livros:
    #     print(livro)  # aqui o __str__ do Livro mostra autor + título


if __name__ == "__main__":...
    # main()
