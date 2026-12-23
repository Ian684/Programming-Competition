w = int(input())
flag = False
for i in range(2 , w//2+1 , 2):
    if not (i & 1) and not ((w-i) & 1):
        flag = True
        break
if flag:
    print("YES")
else:
    print("NO")
