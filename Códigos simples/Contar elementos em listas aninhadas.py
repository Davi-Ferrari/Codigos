soma=0

def contador_elementos(lista):
  soma = 0
  for i in lista:
      if isinstance(i, list):
          soma += contador_elementos(i)
      else:
          soma += 1
  return soma

lista = eval(input())
print(contador_elementos(lista))