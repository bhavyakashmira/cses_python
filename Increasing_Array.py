n = int(input())
arr = list(map(int, input().split()))
ans =0

for i in range ( 1, len(arr)):
    ans += max(0 , arr[i-1] - arr[i])
    arr[i] += max(0 , arr[i-1] - arr[i])

print(ans)
