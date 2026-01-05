i=int(input())
d={}
p={}
for a in range(i):
  m=input().strip()
  n=int(input().strip())
  d[m]=n
c=int(input().strip())
for t in d:
  if(d[t]>c):
    p[t]=d[t]
  else:
    continue
print(p)