soma=0
soma3=0
frase=input()
frase=frase.replace(' ','')
lista=str('qwertyuiopasdfghjklçzxcvbnmQWERTYUIOPASDFGHJKLÇZXCVBNMéáúíóãõÁÉÍÚÓÃÕÀÈÌÒÙÂÊÎÔÛÃÑÜ')
for i in range(len(frase)):
  if frase[i] not in lista:
    soma3+=1
frase1=frase.lower()
for i in range(len(frase)):
  if frase[i]==frase1[i]:
    soma+=1
  else:
    pass
soma2=0
frase2=frase.upper()
for i in range(len(frase)):
  if frase[i]==frase2[i]:
    soma2+=1
  else:
    pass
print('Maiúsculas:',soma2-soma3)
print('Minúsculas:',soma-soma3)