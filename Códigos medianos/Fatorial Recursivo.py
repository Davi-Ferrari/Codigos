'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
f=[]
n=int(input())
if n<0:
    print('Erro: número negativo')
else:
    while n>1:
        f.append(n)
        n=n-1
produto=int(1)
for caracter in f:
    produto*=caracter
print(produto)