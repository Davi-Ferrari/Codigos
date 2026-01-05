lista=list(input().split())
resultado=[]
for i in range(len(lista)):
  for j in range(len(lista)):
    if i!=j:
      if lista[i]==lista[j]:
        resultado.append(False)
        break
    else:
      if i==len(lista)-1:
        resultado.append(True)
if False in resultado:
  print(False)
else:
  print(True)