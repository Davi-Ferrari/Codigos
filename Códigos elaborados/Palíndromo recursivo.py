def p(frase,letra):
    if frase[letra] == frase[len(frase)-1-letra] and letra == len(frase)-1:
        return True 
    elif frase[letra] == frase[len(frase)-1-letra]:
        return p(frase,letra+1)
    else:
        return False

frase=input()
resultado=p(frase,0)
print(resultado)