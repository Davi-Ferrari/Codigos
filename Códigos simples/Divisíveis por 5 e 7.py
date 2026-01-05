a,b=map(int,input().split(','))
lista=[]
for i in range(a,b+1):
  if i%5==0 and i%7==0:
    lista.append(i)
  else:
    continue
if len(lista)==0:
  print('Erro: nenhum número divisível por 5 e 7')
else:
  for i in lista:
    if i==lista[-1]:
      print(i)
    else:
      print(i,end=',')