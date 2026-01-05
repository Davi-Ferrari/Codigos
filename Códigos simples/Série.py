a=int(input())
def série(n):
  if n==0:
    return 0
  else:
    return (1/(n)) + série(n-1)
h=str(série(a))
if h[5]>'5':
  h=float(h)
  print(round(h,3))
else:
  print(h[0:5])