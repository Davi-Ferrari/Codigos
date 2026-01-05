import math

class Circulo(object):
    def __init__(self,raio):
        self.raio=raio
    
    def area(self):
        return f'Área: {float((self.raio**2)*math.pi)}'
    
    def perimetro(self):
        return f'Perímetro: {float(self.raio*2*math.pi)}'
    
c=float(input())
a=Circulo(c)
b=a.area()
d=a.perimetro()
print(f'{b}\n{d}')