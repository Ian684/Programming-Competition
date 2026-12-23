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

def main():
    n , q = map(int , input().split())
    arr = list(map(int , input().split()))
    parent = [-1]*n
    for i in range(1 , n):
        parent[i] = arr[i-1]-1
    up = build(n , parent)
    for i in range(q):
        x , k = map(int , input().split())
        ans = jump(x - 1 , k , up)
        if ans != -1:print(ans + 1)
        else:
            print(-1)

if __name__ == "__main__":
    main()
