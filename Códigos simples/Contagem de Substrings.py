soma=0
a=-1
def substr(str,sub,soma,a):
  a+=1
  if a+len(sub)==len(str):
    if sub==str[a:a+len(sub)]:
      soma+=1
      return print(soma)
    return print(soma)
  elif sub in str[a:a+len(sub)]:
      soma+=1
      return substr(str,sub,soma,a)
  else:
    return substr(str,sub,soma,a)
    
m,b=map(str,input().split())
substr(m,b,soma,a)
