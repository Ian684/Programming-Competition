n , k = map(int , input().split())
arr = list(map(int , input().split()))
aim = arr[k-1]
ans = 0
for i in range(n):
    if arr[i] >= aim and arr[i] != 0:
        ans += 1
print(ans)
