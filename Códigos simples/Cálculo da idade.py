data='05/04/2024'
lista=[]
a=str(input())
c=int(data[-4:])-int(a[-4:])
b=int(data[3:5])-int(a[3:5])
e=int(data[:2])-int(a[:2])

if e<0:
  b+=11
  e+=31
  c+=-1
if b>12:
  b-=12
  c+=1
if b==1:
  print(f'{c} anos, {b} mes e {e} dias')
else:
  print(f'{c} anos, {b} meses e {e} dias')