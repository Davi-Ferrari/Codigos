def multiplicação(a,b):
  if b!=0:
    return a+multiplicação(a,b-1)
  elif b==1:
    return a
  else:
    return 0
a,b=map(int,input().split())
print(multiplicação(a,b))