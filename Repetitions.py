s = input()
m =1
v=1
n = len(s)
for i in  range(0 , len(s)-1) :
    if (i <n-1) and s[i] == s[i+1]:
        v+=1
    else:
        v=1
    m = max(v ,m)
print(m)
