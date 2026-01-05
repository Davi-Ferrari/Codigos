Frase=str(input())
nfrase=Frase.replace(' ','')
cfrase=nfrase[-1::-1]
nfrase=nfrase.lower()
cfrase=cfrase.lower()
if nfrase==cfrase:
    print('Sim')
if nfrase!=cfrase:
    print('Não')
