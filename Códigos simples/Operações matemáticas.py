a=str(input())
if '+' in a:
  b=a.split('+')
  print(f'{int(b[0])+int(b[1])}')
elif '^' in a:
  b=a.split('^')
  if b[0]=='0' and b[1]=='0':
    print('Erro: base e expoente nulos')
  elif b[0]=='0':
    print('0')
  else:
    print(f'{int(b[0])^int(b[1])}')
elif '*' in a:
  b=a.split('*')
  print(f'{int(b[0])*int(b[1])}')
elif '/' in a:
  b=a.split('/')
  if b[1]=='0':
    print('Erro: divisão por zero')
  else:
    c=float(b[0])/int(b[1])
    d=round(c,3)
    print(d)
else:
  b=a.split('-')
  print(f'{int(b[0])-int(b[1])}')