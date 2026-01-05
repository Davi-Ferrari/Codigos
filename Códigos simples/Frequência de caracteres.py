frase=input('')

frequencia={}

for caracter in frase:
    if caracter in frequencia:
        frequencia[caracter]+=1
    else:
        frequencia[caracter]=1

for caracter, quantidade in frequencia.items():
    print(f'{caracter}: {quantidade}')
