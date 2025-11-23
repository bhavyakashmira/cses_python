n = int(input())
mod = 10**9 + 7
m=1
for i in range(n):
    m = (m * 2)
    m = m % mod
print(m)