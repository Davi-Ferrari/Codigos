def potencia(a,b):
    if b==0:
        return 1
    if b==1:
        return a
    return(a*potencia(a,b-1))
a,b=map(int,input().split())
m=potencia(a,b)
print(m)