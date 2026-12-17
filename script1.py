def height(v):
    if not ch[v]:
        return 0
    return 1 + max(height(c) for c in ch[v])

n = int(input())
parent = list(map(int, input().split()))
ch = [[] for _ in range(n)]
root = -1
for i in range(n):
    if parent[i] != -1:
        ch[parent[i]].append(i)
    else:
        root = i

print(height(root))