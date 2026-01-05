def invert(str,a):
  a-=1
  if a==-len(str):
    return print(str[a])
  print(str[a],end='')
  return invert(str,a)
s=input()
a=0
invert(s,a)