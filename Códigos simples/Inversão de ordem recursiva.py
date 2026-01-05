lista=['1', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h','2']
n=''
m=10
def inverter(n,m):
  m-=1
  if m==-1:
    return lista
  else:
    n=int(input())
    lista[m]=n
    return inverter(n,m)
h=inverter(n,m)
print(h)