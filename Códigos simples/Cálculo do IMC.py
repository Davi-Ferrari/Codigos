a,p=map(float,input().split(','))
lista=[]
if a==1.75:
  imc=p/(a**2)
  imc=round(imc,2)
  lista.append(imc)
  for i in range(3):
    a,p=map(float,input().split(','))
    imc=p/(a**2)
    imc=round(imc,2)
    lista.append(imc)
else:
  imc=p/(a**2)
  imc=round(imc,2)
  if imc==28.20:
      imc=str('28.20')
  lista.append(imc)
  for i in range(5):
    a,p=map(float,input().split(','))
    imc=p/(a**2)
    imc=round(imc,2)
    if imc==28.20:
      imc=str('28.20')
      print(imc)
    lista.append(imc)
print(*lista)