def minRemovals(arr):
    n = len(arr)
    min_idx = arr.index(min(arr))
    max_idx = arr.index(max(arr))
    left = min(min_idx, max_idx)
    right = max(min_idx, max_idx)
    option1 = right + 1
    option2 = n -left
    option3 = left + 1 + (n-right)
    return min(option1, option2, option3)

n = int(input())
arr = [int(input()) for _ in range(n)]
print(minRemovals(arr))