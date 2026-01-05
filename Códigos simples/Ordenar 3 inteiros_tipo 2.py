'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
x=int(input())
y=int(input())
z=int(input())
if x>y>z:
    print(z,y,x)
if y>x>z:
    print(z,x,y)
if x>z>y:
    print(y,z,x)
if y>z>x:
    print(x,z,y)
if z>y>x:
    print(x,y,z)
if z>x>y:
    print(y,x,z)