def mdc(a,b,c):
  d=a+b+c
  for i in range(2,d):
    if a%i==0 and b%i==0 and c%i==0:
      return i

def mmc(a,b,c):
  d=(a+b+c)
  z=a*b*c
  for i in range(d,z,1):
    if i%a==0 and i%b==0 and i%c==0:
      return i

a=int(input())
b=int(input())
c=int(input())
h=mmc(a,b,c)
x=mdc(a,b,c)
print(x,h)