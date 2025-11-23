n = int(input())

if n <=3:
    if n==1:
        print(1)
    else:
        print("NO SOLUTION")
else:
    for i in range(1 , n+1):
        if i%2==0:
            print(i ,end=" ")
    for i in range(1 ,n+1):
        if i%2==1:
            print(i , end=" ")