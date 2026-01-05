'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
frase=str(input())
frase=frase.replace(' ','')
frase=frase.lower()
frase_i=frase[-1::-1]
if frase=='':
    print('Erro: entrada inválida, por favor insira uma palavra ou frase')
elif frase_i==frase:
    print('É palíndromo')
else:
    print('Não é palíndromo')
