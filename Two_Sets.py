def fun(l, r):
    ar1 = []
    ar2 = []
    count = 0
    while l<r:
        if count%2==0:
            ar1.append(l)
            ar1.append(r)
        else:
            ar2.append(l)
            ar2.append(r)
        l+=1    
        r-=1
        count+=1
    return ar1, ar2

n = int(input()) 
sum = (n*(n+1))/2
if sum%2==1:
    print("NO")
else:
    print("YES")
    if n%2==0:
        ar1 , ar2 =fun(1, n)
    else:
        ar1 , ar2 = fun(1, n-1)
        ar2.append(n)
    print(len(ar1))
    print(*ar1)
    print(len(ar2))
    print(*ar2)
 
