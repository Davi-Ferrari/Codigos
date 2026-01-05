ano=int(input())
if ano%400==0:
    print('Sim')
elif (ano%4==0) and (ano%100!=0):
    print('Sim')
else:
    print('Nao')