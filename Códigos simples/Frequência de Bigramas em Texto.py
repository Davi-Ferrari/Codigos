lista=[]
d={}
s=input().strip()
s=s.lower()
l=(s).split(' ')
for i in range(len(l)-1):
    if l[i]+' '+l[i+1] in d:
        d[l[i]+' '+l[i+1]]+=1
    else:
        d[l[i]+' '+l[i+1]]=1
for i in range(len(l)-1):
    if l[i]+' '+l[i+1] in lista:
        pass
    else:
        s=l[i]+' '+l[i+1]
        lista.append(str(s))
        print(l[i],l[i+1],end=': ')
        print(d[l[i]+' '+l[i+1]])
