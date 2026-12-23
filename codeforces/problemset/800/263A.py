x , y = None , None
for i in range(5):
    temp = list(map(int , input().split()))
    for j in range(5):
        if temp[j] == 1:
            x , y = i , j
print(abs(x-2)+abs(y-2))
