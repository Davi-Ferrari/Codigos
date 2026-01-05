def Nperfeito(n):
    soma=0
    for i in range(1,n):
        if n%i==0:
            soma+=i
        else:
            pass
    if soma==n:
        print(n,end=' ')
a=int(input())
if a<6:
    print('Erro: valor de N deve ser maior ou igual a 6')
else:
    for n in range(6,a+1):
        Nperfeito(n)
