s = input().strip()

letters = set()
for c in s:
    if c.isalpha():
        letters.add(c)

print(len(letters))