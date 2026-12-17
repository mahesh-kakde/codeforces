import sys

input = sys.stdin.readline

n = int(input())
groups = 0
prev = ""

for _ in range(n):
    s = input().strip()
    if s != prev:
        groups += 1
        prev = s

print(groups)