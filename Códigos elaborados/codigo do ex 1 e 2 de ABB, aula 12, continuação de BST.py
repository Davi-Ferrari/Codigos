class BST(BST): # Continuação da classe BST
    def inserir_iterativo(self, key):
        novo_no = Node(key)

        if self.is_empty():
            self.root = novo_no
            return

        atual = self.root
        while True:
            if key < atual.key:
                if atual.left is None:
                    atual.left = novo_no
                    novo_no.parent = atual
                    return
                atual = atual.left
            else:
                if atual.right is None:
                    atual.right = novo_no
                    novo_no.parent = atual
                    return
                atual = atual.right
#######################################################################
class BST(BST): # Continuação da classe BST
    def transplantar(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        if v:
            v.parent = u.parent

    def minimo(self, node):
        while node.left:
            node = node.left
        return node

    def remover(self, key):
        z = self.search_iterative(key)
        if z is None:
            return

        if z.left is None:
            self.transplantar(z, z.right)
        elif z.right is None:
            self.transplantar(z, z.left)
        else:
            y = self.minimo(z.right)
            if y.parent != z:
                self.transplantar(y, y.right)
                y.right = z.right
                y.right.parent = y
            self.transplantar(z, y)
            y.left = z.left
            y.left.parent = y