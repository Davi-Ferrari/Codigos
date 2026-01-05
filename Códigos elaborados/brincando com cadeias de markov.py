#quero a matriz de transição e a prob de ir do estado n até o estado i em k passos:

def is_square_matrix(m):

    if not isinstance(m, list) or len(m) == 0:
        return False
    n = len(m)
    for row in m:
        if not isinstance(row, list) or len(row) != n:
            return False
    return True

def identidade(n):

    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

def multiplica_matrizes(a, b):

    n = len(a)
    c = [[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0.0
            for k in range(n):
                s += a[i][k] * b[k][j]
            c[i][j] = s
    return c

def matriz_transicao_k(m, k):

    if not is_square_matrix(m):
        raise ValueError("m deve ser uma matriz quadrada (lista de listas).")
    if not isinstance(k, int) or k < 0:
        raise ValueError("k deve ser inteiro não-negativo.")

    n = len(m)
    if k == 0:
        return identidade(n)
    # começa com resultado = P (P^1)
    resultado = [row[:] for row in m]  
    for passo in range(1, k): 
        resultado = multiplica_matrizes(resultado, m)
    return resultado

def prob_k_passos(n_estado, i_estado, m, k):

    if not is_square_matrix(m):
        raise ValueError("m deve ser uma matriz quadrada.")
    n = len(m)
    if not (0 <= n_estado < n) or not (0 <= i_estado < n):
        raise IndexError("índices de estado fora do intervalo.")
    if not isinstance(k, int) or k < 0:
        raise ValueError("k deve ser inteiro não-negativo.")

    pk = matriz_transicao_k(m, k)
    return pk[n_estado][i_estado]


