class Triangulo(object):
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    
    def validar(self):
        if self.a+self.b>self.c and self.a+self.c>self.b and self.c+self.b>self.a:
            return f'Triângulo válido\nPerímetro: {self.a+self.b+self.c}\nÁrea: {(((self.a+self.b+self.c)/2)*(((self.a+self.b+self.c)/2)-self.a)*(((self.a+self.b+self.c)/2)-self.b)*(((self.a+self.b+self.c)/2)-self.c))**0.5}'
        else:
            return f'Triângulo inválido'


a=float(input())
b=float(input())
c=float(input())
d=Triangulo(a,b,c)
e=d.validar()
print(e)