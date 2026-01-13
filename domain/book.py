from domain.autor import Autor

class Livro:
    def __init__(self,autor:Autor, titulo: str) -> None:
        self.autor = autor
        self.titulo = titulo

    def __str__(self) -> str:
        return f'\n=======\nAutor:{self.autor}\nLivro:{self.titulo}\n======='