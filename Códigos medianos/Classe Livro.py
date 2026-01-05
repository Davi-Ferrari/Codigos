class Livro(object):
    def __init__(self,titulo,autor,paginas):
        self.autor=autor
        self.titulo=titulo
        self.paginas=paginas
    
    def show(self):
        if self.paginas<500:
            return f'{self.titulo} por {self.autor}\nLivro Curto'
        else:
            return f'{self.titulo} por {self.autor}\nLivro Longo'

a=input().strip()
b=input().strip()
c=int(input())
d=Livro(a,b,c)
e=d.show()
print(e)