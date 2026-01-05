class Ponto(object):
    def __init__(self,x,y):
        self.x=x
        self.y=y
    
    def distancia(self,outro):
        xdelta=self.x-outro.x
        ydelta=self.y-outro.y
        return f'Distância: {float((xdelta**2+ydelta**2)**0.5)}'
    
a=int(input())
b=int(input())
c=int(input())
d=int(input())
x=Ponto(a,b)
y=Ponto(c,d)
c=x.distancia(y)
print(c)