class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerdo = None
        self.direito = None

class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    def buscar_no(self, valor, no=None):
        if no is None:
            no = self.raiz
            if no is None:
                return None
        if no.valor == valor:
            return no
        if no.esquerdo is not None:
            encontrado = self.buscar_no(valor, no.esquerdo)
            if encontrado is not None:
                return encontrado
        if no.direito is not None:
            encontrado = self.buscar_no(valor, no.direito)
            if encontrado is not None:
                return encontrado
        return None

    def adicionar(self, nome_novo, nome_pai, posicao):
        novo_no = No(nome_novo)

        if self.raiz is None:
            if nome_pai == 'None':
                self.raiz = novo_no
                return True
            else:
                print("Erro! Pai não encontrado!")
                return False

        pai_no = self.buscar_no(nome_pai)
        if pai_no is None:
            print("Erro! Pai não encontrado!")
            return False

        if posicao == 'e':
            if pai_no.esquerdo is not None:
                print("Erro! Filho já existe!")
                return False
            pai_no.esquerdo = novo_no
        elif posicao == 'd':
            if pai_no.direito is not None:
                print("Erro! Filho já existe!")
                return False
            pai_no.direito = novo_no
        else:
            print("Erro! Opção de posição errada!")
            return False

        return True

    def pre_ordem(self, no, resultado):
        if no:
            resultado.append(no.valor)
            self.pre_ordem(no.esquerdo, resultado)
            self.pre_ordem(no.direito, resultado)

    def em_ordem(self, no, resultado):
        if no:
            self.em_ordem(no.esquerdo, resultado)
            resultado.append(no.valor)
            self.em_ordem(no.direito, resultado)

    def pos_ordem(self, no, resultado):
        if no:
            self.pos_ordem(no.esquerdo, resultado)
            self.pos_ordem(no.direito, resultado)
            resultado.append(no.valor)

    def altura(self, no):
        if no is None:
            return -1
        return 1 + max(self.altura(no.esquerdo), self.altura(no.direito))


def main():
    arvore = ArvoreBinaria()
    n = int(input())
    erro = False  

    for i in range(n):
        entrada = input().split()
        if len(entrada) == 1:
            if not arvore.adicionar(entrada[0], 'None', None):
                erro = True
                break
        elif len(entrada) == 3:
            nome, pai, posicao = entrada
            if not arvore.adicionar(nome, pai, posicao):
                erro = True
                break
        else:
            print("Erro! Entrada inválida!")
            erro = True
            break

    if erro:
        return

    pre = []
    em = []
    pos = []
    arvore.pre_ordem(arvore.raiz, pre)
    arvore.em_ordem(arvore.raiz, em)
    arvore.pos_ordem(arvore.raiz, pos)
    alt = arvore.altura(arvore.raiz)

    print(';'.join(pre) + ';')
    print(';'.join(em) + ';')
    print(';'.join(pos) + ';')
    print(alt)


if __name__ == "__main__":
    main()
