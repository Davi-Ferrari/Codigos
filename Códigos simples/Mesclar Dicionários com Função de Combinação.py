d1={}
d2={}
def dicionario(d):
  i=int(input())
  for j in range(i):
    a=input().strip()
    b=int(input().strip())
    d[a]=b
dicionario(d1)
dicionario(d2)
for i in d2:
  if i in d1:
    d1[i]=int(d2[i])+int(d1[i])
  else:
    d1[i]=d2[i]
print(d1)