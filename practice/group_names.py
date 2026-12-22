names=input().lower().split()
n={}
for i in names:
    if i[0] not in n:
        n[i[0]]=[i]
    else:
        n[i[0]].append(i)
print(n)