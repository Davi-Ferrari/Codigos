frase=str(input())
soma=0
def contar_parenteses(frase,soma):
  if '(' in frase:
    soma+=1
    return contar_parenteses(frase.replace('(','',1),soma)
  elif ')' in frase:
    soma-=1
    return contar_parenteses(frase.replace(')','',1),soma)
  else:
    return soma


if contar_parenteses(frase,soma)==0:
  print(True)
else:
  print(False)