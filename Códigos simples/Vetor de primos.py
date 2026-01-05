n=int(input())
b=int(input())


lista=[]


def primo(n):
  
  for i in range(2,n):
    
    if n%i==0:
      
      return 0
    
   
  return 1


def primoe(a,b):
  
  for i in range(a,b+1):
    
    if primo(i)==1:
   
      lista.append(i)
  
    else:
  
      pass
 
  return lista


h=primoe(n,b)


print(h)