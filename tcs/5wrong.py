import sys

def find(arr , pp , qq , b , pre):
    ans = -1
    best = (-1 , -1)

    for i in range(len(arr)):
        q , w , limit , r , e , ew , p , pw = arr[i]

        if e > 0:
            now = (4 , ew)

        elif p > 0 and pw >= pp:
            now = (3 , pw)

        elif q > 0 and w >= limit:
            now = (2 , w)

        elif q > 0 or p > 0:
            if i == pre:
                check = False
                for j in range(len(arr)):
                    if j != i and arr[j][0] > 0:
                        check = True
                        break
                if check:continue

            score = 2*q+w

            if q >= qq:
                score += b

            now = (1 , score)

        else:
            continue

        if now > best:
            best = now
            ans = i

    return ans

def solve(arr , gmin , gmax , pp , qq , b , c , pre):
    ans = 0

    while True:
        i = find(arr , pp , qq , b , pre)
        if i == -1:break

        q , w , limit , r , e , ew , p , pw = arr[i]

        time = (q+r-1)//r
        time = min(gmax , max(gmin , time))

        if p > 0:
            time = min(gmax , time+c)

        left = time

        arr[i][4] = 0

        if p > 0 and left >= c:
            left -= c
            arr[i][6] = 0

        arr[i][0] = max(0 , q-left*r)

        count = (arr[i][0]+r-1)//r
        time += count//gmax*gmax
        if count % gmax:
            time += max(gmin , count%gmax)
        arr[i][0] = 0

        for j in range(len(arr)):
            if arr[j][0] > 0:
                arr[j][1] += time
            else:
                arr[j][1] = 0

            if arr[j][4] > 0:
                arr[j][5] += time
            else:
                arr[j][5] = 0

            if arr[j][6] > 0:
                arr[j][7] += time
            else:
                arr[j][7] = 0

        ans += time
        pre = i

    return ans

def main():
    data = list(map(int , sys.stdin.read().split()))

    n , gmin , gmax , pp , qq , b , c , pre = data[:8]

    arr = []

    for i in range(n):
        tmp = data[8+i*8:16+i*8]

        if tmp[0] == 0:tmp[1] = 0
        if tmp[4] == 0:tmp[5] = 0
        if tmp[6] == 0:tmp[7] = 0

        arr.append(tmp)

    pre -= 1

    ans = solve(arr , gmin , gmax , pp , qq , b , c , pre)

    print(ans , end="")

if __name__ == "__main__":
    main()
