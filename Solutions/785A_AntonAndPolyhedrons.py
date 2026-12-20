import sys

input = sys.stdin.readline

faces = {
    "Tetrahedron": 4,
    "Cube": 6,
    "Octahedron": 8,
    "Dodecahedron": 12,
    "Icosahedron": 20,
}

n = int(input())
total = 0

for _ in range(n):
    s = input().strip()
    total += faces[s]

print(total)