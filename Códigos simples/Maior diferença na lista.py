s=[]
b=[]
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
s.append(int(input()))
for i in range(len(s)-1):
  b.append(abs(s[1+i]-s[i]))
b.sort()
print(b[-1])