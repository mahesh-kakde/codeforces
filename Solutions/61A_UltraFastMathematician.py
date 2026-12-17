s1 = input().strip()
s2 = input().strip()

result = []
for i in range(len(s1)):
    if s1[i] != s2[i]:
        result.append("1")
    else:
        result.append("0")

print("".join(result))