class Complexos(object):
    def __init__(self,real,imag):
        self.real=float(real)
        self.imag=float(imag)
    
    def __add__(self,outro):
        return f'{(self.real+outro.real):.2f}+{(self.imag+outro.imag):.2f}i'
    
    def __sub__(self,outro):
        return f'{(self.real-outro.real):.2f}+{(self.imag-outro.imag):.2f}i'
    
    def __eq__(self,outro):
        return self.real==outro.real and self.imag==outro.imag
    
    def __mul__(self,outro):
        return f'{(self.real*outro.real - self.imag*outro.imag):.2f}+{(self.imag*outro.real +self.real*outro.imag):.2f}i'
    
    def __truediv__(self, outro):
        r=outro.real**2+outro.imag**2
        return f'{((self.real*outro.real+self.imag*outro.imag)/r):.2f}+{((self.imag*outro.real-self.real*outro.imag)/r):.2f}i'   
    
    def __abs__(self):
        return f'{((self.real**2 + self.imag**2)**0.5):.2f}'

u=input().strip()
lista=u.split(' ')
x,y=input().split(',')
a,b=input().split(',')
p1=Complexos(x,y)
p2=Complexos(a,b)
for i in lista:
    if i=='==':
        print(f'==:{p1==p2}')
    elif i=='abs':
        print(f'abs:{p1.__abs__()}')
        print(f'abs:{p2.__abs__()}')
    elif i=='/':
        print(f'/:{p1/p2}')
    elif i=='+':
        print(f'+:{p1+p2}')
    elif i=='-':
        print(f'-:{p1-p2}')
    else:
        print(f'*:{p1*p2}')