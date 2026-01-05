def soma_subconjuntos(numeros,alvo,idx=0):
  if alvo == 0:
    return True
  if idx == len(numeros) or alvo<0:
    return False
  incluir=soma_subconjuntos(numeros,alvo-numeros[idx],idx+1)
  excluir=soma_subconjuntos(numeros,alvo,idx+1)
  return incluir or excluir
dados=list(map(int,input().split()))
numeros,alvo=dados[0:len(dados)-1],dados[-1]
print(soma_subconjuntos(numeros,alvo))