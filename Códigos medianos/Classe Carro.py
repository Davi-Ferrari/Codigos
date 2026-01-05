class Carro(object):
    def __init__(self, marca, modelo, idade):
        self.marca = marca
        self.modelo = modelo
        self.idade = idade
    
    def show(self):
        return f'{self.marca} {self.modelo}, {2024 - self.idade} anos de uso'

a = input().strip()
b = input().strip()
c = int(input())

d = Carro(a, b, c)
f = d.show()
print(f)
