entrada = input()
entrada=entrada.lower()
palavras = entrada.split()
frequencia = {}

for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

for palavra, contagem in frequencia.items():
    print(f'{palavra}: {contagem}')
