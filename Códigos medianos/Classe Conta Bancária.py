class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
        else:
            print("O valor do depósito deve ser positivo.")

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saque inválido.")

    def saldo_final(self):
        return self.saldo

    def __add__(self, outro):
        if isinstance(outro, ContaBancaria):
            return ContaBancaria(f"{self.titular} & {outro.titular}", self.saldo + outro.saldo)
        return NotImplemented

    def __sub__(self, outro):
        if isinstance(outro, ContaBancaria):
            return ContaBancaria(f"{self.titular} - {outro.titular}", self.saldo - outro.saldo)
        return NotImplemented

    def __str__(self):
        return f"Titular: {self.titular}, Saldo: {self.saldo}"


titular = input("")
saldo_inicial = float(input(""))
c1 = ContaBancaria(titular, saldo_inicial)

deposito = float(input(""))
c1.depositar(deposito)

saque = float(input(""))
c1.sacar(saque)

print('Saldo final:',c1.saldo_final())
