vogais=str('aeiouáéíóúãõàèìòùâêîôûãõ')
consoantes=str('qwrtypsdfghjklçzxcvbnm')
soma=0
soma2=0
a=str(input())
a=a.lower()
a=a.replace(' ','')
for i in a:
  if i in vogais:
    soma2+=1
  elif i in consoantes:
    soma+=1
print(f'Vogais: {soma2}')
print(f'Consoantes: {soma}')
