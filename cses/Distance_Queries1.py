from collections import deque
import sys
input = sys.stdin.buffer.readline

def bfs(n, lines):
    q = deque([0])
    parent = [-1]*n
    depth = [0]*n
    check = [False]*n
    check[0] = True

    while q:
        now = q.popleft()

        for v in lines[now]:
            if check[v]:
                continue
            check[v] = True
            parent[v] = now
            depth[v] = depth[now] + 1
            q.append(v)

    return parent, depth

def jump(u, k, up):
    if k >= len(up[0]):
        return -1

    for i in range(k.bit_length()):
        if (k >> i) & 1:
            u = up[i][u]
            if u == -1:
                return -1
    return u

def build(n, parent):
    log = n.bit_length()
    up = [[-1]*n for _ in range(log)]
    up[0] = parent

    for k in range(1, log):
        prev = up[k-1]
        curr = up[k]

        for v in range(n):
            p = prev[v]
            if p != -1:
                curr[v] = prev[p]

    return up

def lca(a, b, up, depth):
    if depth[a] < depth[b]:
        a, b = b, a

    k = depth[a] - depth[b]
    i = 0

    while k:
        if k & 1:
            a = up[i][a]
        k >>= 1
        i += 1

    if a == b:
        return a

    for i in range(len(up)-1, -1, -1):
        row = up[i]
        x = row[a]
        y = row[b]

        if x != y:
            a, b = x, y

    return up[0][a]

def main():
    n, q = map(int, input().split())
    lines = [[] for _ in range(n)]

    for _ in range(n-1):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        lines[a].append(b)
        lines[b].append(a)

    parent, depth = bfs(n, lines)
    up = build(n, parent)

    res = []
    for _ in range(q):
        a, b = map(int, input().split())
        a -= 1
        b -= 1

        c = lca(a, b, up, depth)
        res.append(str(depth[a] + depth[b] - 2*depth[c]))

    sys.stdout.write("\n".join(res))

if __name__ == "__main__":
    main()

