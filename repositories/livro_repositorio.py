import json
from domain.autor import Autor
from domain.book import Livro

class LivroRepository:
    def __init__(self):
        self.lista = []

    def carregar_dados(self):
        with open("data/livros.json", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

            self.lista = dados

        return dados

    def informacoes(self, dic: dict) -> object:
        autor = dic["autor"]
        titulo = dic["titulo"]

        autor_obj = Autor(autor)

        livro = Livro(autor_obj, titulo)
        return livro
    
    def salvar_dados(self):
        ARQUIVO_LIVROS = "data/livros.json"
        with open(ARQUIVO_LIVROS, 'w', encoding="utf-8") as arquivo:
            json.dump(self.lista, arquivo)
    
    # Métodos para (1)Adicionar | (2)Listar | (3)Buscar
    def adicionar_livro(self, autor: str, titulo: str):
        dic = {}
        dic['autor'] = autor
        dic['titulo'] = titulo
        self.lista.append(dic)
        self.salvar_dados()

    def listar_livros(self):
        lista_livros = []
        for dic in self.lista:
            livro = self.informacoes(dic)
            lista_livros.append(livro)
        return lista_livros
    
    def buscar(self, autor: str, titulo: str):
        for dic in self.lista:

            if dic['autor'] != autor or dic['titulo'] != titulo:
                print('Livro não encontrado!')
            
