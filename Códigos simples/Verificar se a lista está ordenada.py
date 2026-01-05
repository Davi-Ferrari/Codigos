lista=list(input().split())
def verificação(n):
  if n==sorted(n):
    return True
  else:
    return False
print(verificação(lista))