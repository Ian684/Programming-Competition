x = int(input())
ans = 0
for i in range(5 , 0 , -1):
    ans += x // i
    x %= i
print(ans)
