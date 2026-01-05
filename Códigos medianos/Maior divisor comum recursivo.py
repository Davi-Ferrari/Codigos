def mdc(a,b,c):
  c-=1
  if a>b:
    a,b=b,a
  if a%c==0 and b%c==0:
    return print(c)
  else:
    return mdc(a,b,c)
a,b=map(int,input().split())
if a>b:
  a,b=b,a
c=a
mdc(a,b,c)