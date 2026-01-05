lista=[]
def nprimo(n):
  for i in range(2,n):
    if n%i==0:
      return False
    else:
      pass
  return n
n=int(input())
for i in range(2,n+1):
  h=nprimo(i)
  if h==False or h==None:
    pass
  else:
    print(h)