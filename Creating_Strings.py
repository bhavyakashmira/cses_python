f = set()

def rec(arr, path, used):
    if len(path) == len(arr):
        f.add("".join(path))
        return
    
    for i in range(len(arr)):
        if used[i]: 
            continue
        used[i] = True
        path.append(arr[i])
        rec(arr, path, used)
        path.pop()
        used[i] = False

s = input()
arr = list(s)
used = [False] * len(arr)

rec(arr, [], used)

print(len(f))
f = sorted(f)
for x in f:
    print(x)
