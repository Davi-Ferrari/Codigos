class Produto(object):
    def __init__(self,produto,preço,desconto):
        self.produto=produto
        self.preco=preço
        self.desconto=desconto
    
    def show(self):
        if self.preco>=0 and self.desconto>=0:
            return f'Produto: {self.produto}, Preço Original: R$ {"%.2f"%self.preco}, Preço com Desconto: R$ {"%.2f"%(self.preco*(1-(self.desconto/100)))}'
        else:
            return f"O preço original e o desconto devem ser números positivos."

a=input().strip()
b=float(input())
c=float(input())
d=Produto(a,b,c)
e=d.show()
print(e)
