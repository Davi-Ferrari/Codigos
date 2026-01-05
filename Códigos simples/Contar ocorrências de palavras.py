lista=str(input())
d={}
for i in lista:
  if i in d:
    d[i]+=1
  else:
    d[i]=1
print(d)