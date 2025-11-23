n = int(input())

val =5
count = 0
for i in range(1, 18):
    if val >n:
        break
    count += int(n/val)
    val *=5

print(count)