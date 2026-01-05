senha=input()
soma_Ma=0
soma_Mi=0
soma_Nu=0
numeros='0123456789'
if len(senha)<8:
    print('Invalida')
else:
    senha2=senha.lower()
    senha3=senha.upper()
    for i in senha:
        if i not in senha2:
            soma_Ma+=1
    for j in senha:
        if j not in senha3:
            soma_Mi+=1
    for k in senha:
        if k in numeros:
            soma_Nu+=1
    if soma_Ma<1 or soma_Mi<1 or soma_Nu<1:
        print('Invalida')
    else:
        if soma_Ma+soma_Mi+soma_Nu<len(senha):
            print('Valida')
        else:
            print('Invalida')