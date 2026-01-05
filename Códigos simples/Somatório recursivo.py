def soma(n):
  if n == 1:
    return 1
  else:
    return n + soma(n-1)
a=int(input())
print(soma(a))