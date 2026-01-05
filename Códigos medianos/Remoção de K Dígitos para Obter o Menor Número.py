a,b=map(str,input().split())
b=int(b)
lista=[]
for i in range(len(a)-b+1):
  c=str(a[0:i]+a[i+b:])
  lista.append(c)
lista.sort()
if len(lista)==1:
  print(0)
else:
  m=int(lista[0])
  print(m)