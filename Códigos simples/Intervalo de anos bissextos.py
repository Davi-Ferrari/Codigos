x=int(input())
y=int(input())
lista=[]
def BIXEXTO(n):
    if n%400==0:
        print(n)
    elif (n%4==0) and (n%100!=0):
        print(n)
    else:
        pass
for n in range(x,y+1):
    BIXEXTO(n)