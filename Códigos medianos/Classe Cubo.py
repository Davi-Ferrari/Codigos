class Cubo(object):
    def __init__(self,aresta):
        self.aresta=aresta
    
    def calcular_volume(self):
        if self.aresta>=0:
            return f'Volume: {"%.1f"%self.aresta**3}'
        else:
            return f'A aresta deve ser um número positivo.'
    
    def calcular_areasuperficie(self):
        return f'Área da Superfície: {6*(self.aresta**2)}'


a=float(input())
b=Cubo(a)
c=b.calcular_areasuperficie()
d=b.calcular_volume()
print(d)
if d!='A aresta deve ser um número positivo.':
    print(c)
else:
    pass
