n = int(input())

parts = []
for i in range(n):
    if i % 2 == 0:
        parts.append("I hate")
    else:
        parts.append("I love")

print(" that ".join(parts) + " it")