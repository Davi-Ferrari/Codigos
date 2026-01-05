def primo(n):
  if n == 1:
    return '0'
  for i in range(2,n):
    if n % i == 0:
      return '0'
  return '1'
lista=[]
def primos_intervalos(a,b):
  for i in range(a,b+1):
    if primo(i) == '1':
      lista.append(i)
  return lista
a=int(input())
b=int(input())
print(primos_intervalos(a,b))