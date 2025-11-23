s = input()
arr = [0] * 26
for c in s:
    arr[ord(c) - ord('A')] += 1
odd_count = 0
for count in arr:
    if count % 2 == 1:
        odd_count += 1
if odd_count > 1:
    print("NO SOLUTION")
    exit()
f = []
m = ''
for i in range(26):
    if arr[i]%2==1:
        m = chr(i + ord('A'))*arr[i]
    else:
        f.append(chr(i+ord('A'))*(arr[i]//2))
first_half = ''.join(f)
print(first_half + m + first_half[::-1])