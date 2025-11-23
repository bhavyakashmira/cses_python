def rec(i , arr, curr_sum, total):
    if i == len(arr):
        return abs(total - 2 * curr_sum)
    pick = rec(i+1 , arr ,curr_sum + arr[i], total)
    not_pick = rec(i+1, arr ,curr_sum, total)
    return min(pick ,not_pick)

n =int(input())
arr = list(map(int , input().split()))
total = sum(arr)
result = rec(0 , arr ,0, total)
print(result)