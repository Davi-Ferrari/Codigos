'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
A=int(input())
if (A%4)==0 and (A%100)!=0:
    print('Sim')
elif (A%400)==0:
    print('Sim')
else:
    print('Nao')