'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
x=int(input())
y=int(input())
z=int(input())
if x<=0:
    print('Inválido')
elif z<=0:
    print('Inválido')
elif y<=0:
    print('Inválido')
elif x+y<z or x+z<y or y+z<x:
    print('Inválido')
elif x==z and z==y:
    print('Equilátero')
elif x==z or x==y or z==y:
    print('Isósceles')
else:
    print('Escaleno')