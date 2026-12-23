from collections import deque
import sys
input = sys.stdin.buffer.readline

def bfs(n , lines):
    q = deque([])
    q.append([0 , 0])
    parent = [-1]*n
    depth = [0]*n
    check = [False]*n
    check[0] = True
    while q:
        now , d = q.popleft()

        for _next in lines[now]:
            if check[_next]:continue
            parent[_next] = now
            check[_next] = True
            depth[_next] = d + 1
            q.append([_next , d + 1])

    return parent , depth

def jump(u , k , up):
    if k >= len(up[0]):
        return -1
    for i in range(len(up)):
        if (k >> i) & 1:
            u = up[i][u]
            if u == -1:
                return -1
    return u

def build(n , parent):
    log = n.bit_length()
    up = [[-1]*n for _ in range(log)]
    up[0] = parent
    for k in range(1 , log):
        for v in range(n):
            if up[k-1][v] != -1:
                up[k][v] = up[k-1][up[k-1][v]]
    return up

def lca(a , b , up , depth):
    if depth[a] < depth[b]:
        a , b = b , a
    
    a = jump(a , depth[a]-depth[b] , up)
    if a == b:
        return a

    for i in range(len(up)-1 , -1 , -1):
        if up[i][a] != up[i][b]:
            a = up[i][a]
            b = up[i][b]
    return up[0][a]

def dis(a , b , root , depth):
    return depth[a] + depth[b] - 2*depth[root]

def main():
    n , q = map(int , input().split())
    lines = [[] for _ in range(n)]
    for i in range(n-1):
        a , b = map(int , input().split())
        a -= 1
        b -= 1
        lines[a].append(b)
        lines[b].append(a)
    parent , depth = bfs(n , lines)
    up = build(n , parent)
    res = []
    for i in range(q):
        a , b = map(int , input().split())
        a -= 1
        b -= 1
        root = lca(a , b , up , depth)
        ans = dis(a , b , root , depth)
        res.append(str(ans))
    sys.stdout.write("\n".join(res))

if __name__ == "__main__":
    main()
