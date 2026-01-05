def divisor(n):
    divisores_n=[]
    for i in range(1,n):
        if n%i==0:
            divisores_n.append(i)
    return divisores_n



valor_inicial=int(input())

if valor_inicial==1:
    
    valor,potência=map(float,input().split())
    
    potência=int(potência)
    
    soma=0
    
    for i in range(1,potência+1):
       
        soma+=(valor**i)/i
    
    print('%.2f'%soma)




else:
    
    b=int(input())
    
    print(divisor(b))