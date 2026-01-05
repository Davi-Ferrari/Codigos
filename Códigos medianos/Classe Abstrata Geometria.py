import math

class FormaGeometrica(object):
    def __init__(self,nome):
        self.nome=nome
    
    def calcular_area(self):
        pass


class Quadrado(FormaGeometrica):
    
    def __init__(self,nome,lado):
        super().__init__(nome)
        self.lado=lado
    
    def calcular_area(self):
        return f'A área do quadrado é: {self.lado**2}'

class Retângulo(FormaGeometrica):
    
    def __init__(self,nome,largura,altura):
        super().__init__(nome)
        self.altura=altura
        self.largura=largura
    
    def calcular_area(self):
        return f'A área do retângulo é: {self.altura*self.largura}'
    
class Circulo(FormaGeometrica):
    def __init__(self,nome,raio):
        super().__init__(nome)
        self.raio=raio
    
    def calcular_area(self):
        return f'A área do círculo é: {(self.raio**2)*math.pi}'

def main():
    forma_nome = input().strip()
    
    if forma_nome.lower() == "quadrado":
        lado = float(input(""))
        forma = Quadrado("Quadrado", lado)
    
    elif forma_nome.lower() == "retângulo":
        largura = float(input(""))
        altura = float(input(""))
        forma = Retângulo("Retângulo", largura, altura)
    
    elif forma_nome.lower() == "círculo":
        raio = float(input(""))
        forma = Circulo("Círculo", raio)
    else:
        print("Forma geométrica não reconhecida.")
        return

    print(forma.calcular_area())

if __name__ == "__main__":
    main()





