TC_1=str(input())
TC=TC_1[0:len(TC_1)-2:]
TC=float(TC)

TF=float((TC*9/5)+32)
TK=float(TC+273)

TF=round(TF,1)
TK=int(TK)

TF=str(TF)

if TF[len(TF)-1:len(TF):1]=='0':
    TF_1=TF[0:len(TF)-2:]
    print(f'{TF_1} F')
    print(f'{TK} K')
else:
    print(f'{TF} F')
    print(f'{TK} K')
