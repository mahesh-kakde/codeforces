n = int(input())
heights = list(map(int, input().split()))

max_idx = 0
min_idx = 0
for i in range(1, n):
    if heights[i] > heights[max_idx]:
        max_idx = i
    if heights[i] <= heights[min_idx]:
        min_idx = i

swaps = max_idx + (n - 1 - min_idx)
if max_idx > min_idx:
    swaps -= 1

print(swaps)