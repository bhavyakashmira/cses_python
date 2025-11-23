n = int(input())

for i in range(n):
    x,y = map(int, input().split())

    if x%2 ==0 and y%2==1:
        x1 = max(x, y)
        y1 = min(x,y)
        ans = x1*x1 - (y1-1)
    elif x%2==0 and y%2==0:
        if x>=y:
            ans = x*x -(y-1)
        else :
            ans = (y-1)*(y-1) +x
    elif x%2==1 and y%2==1:
        if y>=x:
            ans = y*y - (x-1)
        else:
            ans = (x-1)*(x-1) + y
    else:
        x1 = min(x, y)
        y1 = max(x,y)
        ans = (y1-1)*(y1-1) + x1
    print(ans)