import sys
input = sys.stdin.buffer.readline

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
    a = jump(a , depth[a] - depth[b] , up)
    if a == b:
        return a
    for i in range(len(up)-1 , -1 , -1):
        if up[i][a] != up[i][b]:
            a = up[i][a]
            b = up[i][b]
    return up[0][a]

def main():
    n , q = map(int , input().split())
    arr = list(map(int , input().split()))
    parent = [-1]*n
    for i in range(1 , n):
        parent[i] = arr[i-1]-1
    up = build(n , parent)

    depth = [0]*n
    for i in range(1 , n):
        depth[i] = depth[parent[i]] + 1

    res = []
    for i in range(q):
        a , b = map(int , input().split())
        ans = lca(a-1 , b-1 , up , depth)
        res.append(str(ans+1))

    sys.stdout.write("\n".join(res))

if __name__ == "__main__":
    main()

