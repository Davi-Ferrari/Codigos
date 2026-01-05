class Funcionario(object):
    def __init__(self,nome,salario,departamento):
        self.nome=nome
        self.salario=salario
        self.departamento=departamento
    
    def set_departamento(self,departamento):
        self.departamento=departamento
        print(self.nome,self.salario,self.departamento)
    
    def set_salario(self,horas):
        if horas>50:
            self.horas_extras=horas-50
            self.valor_extra=self.horas_extras*(self.salario/50)
            self.salario=self.salario+self.valor_extra
            print(self.nome,self.salario,self.departamento)
        else:
            print(self.nome,self.salario,self.departamento)



lista=[]
lista_salario=[]
i=int(input())
for a in range(i):
    b,c,d=input().split()
    c=float(c)
    e=Funcionario(b,c,d)
    lista.append(e)
i=int(input())
if i==1:
    b,c=input().split()
    c=float(c)
    for j in lista:
        if j.nome==b:
            j.set_salario(c)
elif i==2:
    for j in lista:
        lista_salario.append(j.salario)
    c=max((lista_salario))
    for j in lista:
        if j.salario==c:
            print(j.nome,j.salario,j.departamento)
elif i==3:
    a,b=input().split()
    for i in lista:
        if i.nome==a:
            i.set_departamento(b)
else:
    for j in lista:
        lista_salario.append(j.salario)
    print(f'{(sum(lista_salario)/len(lista_salario)):.2f}')
    
    