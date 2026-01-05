lista=[]
n=int(input())
for i in range(2,n-1):
  if n%i==0:
    lista.append(i)
  else:
    pass
if n==1 or n==0:
  print('Não é primo')
else:
  if len(lista)==0:
    print('É primo')
  else:
    print('Não é primo')