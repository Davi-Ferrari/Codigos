class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def calcular_bonus(self):
        return self.salario*1.1

class Gerente(Funcionario):
    def __init__(self,nome,salario,departamento):
        super().__init__(nome,salario)
        self.departamento=departamento
    
    def calcular_bonus(self):
        return self.salario * 1.20

a=input().strip()
b=float(input())
c=input().strip()
d=float(input())
f=input().strip()
funcionario=Funcionario(a,b)
gerente=Gerente(c,d,f)
print(f"{funcionario.nome}: Salário com bônus = {funcionario.calcular_bonus():.1f}")
print(f"{gerente.nome}: Salário com bônus = {gerente.calcular_bonus():.1f}")