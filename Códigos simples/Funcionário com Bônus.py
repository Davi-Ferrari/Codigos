class Funcionario(object):
    def __init__(self,funcionario,salario,bonus):
        self.funcionario=funcionario
        self.salario=salario
        self.bonus=bonus
    
    def show(self):
        if self.salario>=0 and self.bonus>=0:
            return f'Funcionário: {self.funcionario}, Salário Base: R$ {"%.2f"% self.salario}, Bônus: R$ {"%.2f"%(self.salario*self.bonus*0.01)}, Salário Total: R$ {"%.2f"%(self.salario+self.salario*self.bonus*0.01)}'
        else:
            return 'O salário e o percentual de bônus devem ser números positivos.'

a=input().strip()
b=float(input())
c=float(input())
d=Funcionario(a,b,c)
e=d.show()
print(e)