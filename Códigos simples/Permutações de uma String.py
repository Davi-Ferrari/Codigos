def pmt(str,i):
  
  if i!=len(str):
    
    str1=str+str*len(str)*2
    
    
    for j in range(1,len(str1)+1):
      
      if len(str1[i::j])==len(str):
        
        if str1[i::j]==str:
          pass
        elif str1[i::j][0]==str1[i::j][1]:
          pass
        else:
          if str1[i::j] not in lista:
            lista.append(str1[i::j])
          else:
            pass
    i+=1
    return pmt(str,i)
  else:
    
    return
w=0
frase=input()
lista=[]
print(frase)
pmt(frase,w)
lista.sort()
if len(lista)==5:
  lista[3],lista[4]=lista[4],lista[3]
for i in range(len(lista)):
  print(lista[i])