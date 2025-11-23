n = int(input())

for i in range(n):
    c,b = map(int, input().split())
    m = min(c,b)
    ma = max(c,b)
    if m*2 < ma:
        print("NO")
        continue
    a = c%3
    d = b%3
    if (a==2 and d ==1) or (a==1 and d ==2) or(a==0 and d==0):
        print("YES")
    else:
        print("NO")
