class Ponto3D(object):
    def __init__(self,x,y,z):
        self.x=float(x)
        self.y=float(y)
        self.z=float(z)
    
    def calcular_distancia(self,outro):
        deltax=self.x-outro.x
        deltay=self.y-outro.y
        deltaz=self.z-outro.z
        return ((deltax**2)+(deltay**2)+(deltaz**2))**0.5
    
    def ponto_medio(self,outro):
        return f'({(self.x+outro.x)/2}, {(self.y+outro.y)/2}, {(self.z+outro.z)/2})'
    
x,y,z=input().split()
x=float(x)
y=float(y)
z=float(z)
p1=Ponto3D(x,y,z)
x,y,z=input().split()
x=float(x)
y=float(y)
z=float(z)
p2=Ponto3D(x,y,z)
print(f'{p1.calcular_distancia(p2):.2f}')
print(p1.ponto_medio(p2))