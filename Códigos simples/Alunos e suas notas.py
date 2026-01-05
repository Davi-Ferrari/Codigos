d=eval(input())
lista=list(d.keys())
for i in lista:
    a=0
    a=d[i]
    soma=0
    for j in a:
        soma+=j/len(a)
    d[i]=round(soma,2)
print(d)