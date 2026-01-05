'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
n=int(input())

sequencia=[0,1,1]
for i in range(0,n-1):
    sequencia.append(sequencia[-1]+sequencia[-2])

if n==1:
    print('0')
else:
    print(*sequencia[0:n])
