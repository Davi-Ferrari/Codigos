class Retangulo(object):
    def __init__(self,largura,altura):
        self.altura=altura
        self.largura=largura
    
    def calcular_area(self):
        return f'Área: {self.altura*self.largura}'
    
    def calcular_perimetro(self):
        return f'Perímetro: {2*(self.altura+self.largura)}'
    

a=float(input())
b=float(input())
c=Retangulo(a,b)
d=c.calcular_perimetro()
e=c.calcular_area()
print(e)
print(d)
