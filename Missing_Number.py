n = int(input())
arr = list(map(int, input().split()))

count = 0
for i in range (1, n + 1):
    count ^=i

for num in arr:
    count ^=num
print(count)