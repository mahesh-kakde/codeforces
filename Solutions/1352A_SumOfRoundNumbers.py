import sys

input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    parts = []
    place = 1

    while n > 0:
        digit = n % 10
        if digit != 0:
            parts.append(digit * place)
        n //= 10
        place *= 10

    print(len(parts))
    print(*parts)