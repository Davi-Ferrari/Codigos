lista=[1,1]
def fibonnaci(n):
  lista.append(lista[-1]+lista[-2])
  if len(lista)==n:
    return lista[-2]
  else:
    return fibonnaci(n)
n=int(input())
h=fibonnaci(n)
print(h)