x=int(input())
lista=[]
for i in range(2*x):
  y=str(input().strip())
  lista.append(y)

d={}

for l in range(0,len(lista),2):
  d[lista[l]]=lista[l+1]
print(d)