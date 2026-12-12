def solve(arr , ql , qr):
    ans = 0
    for t in range(ql , qr+1):
        check = set()

        for id , x , y , w , h , l , r in arr:
            if t < l or t > r:continue

            for i in range(x , x+w):
                for j in range(y , y+h):
                    check.add((i , j))

        ans = max(ans , len(check))

    return ans

def main():
    w , h , n , k = map(int , input().split())
    arr = []

    for i in range(k):
        arr.append(list(map(int , input().split())))

    ql , qr = map(int , input().split())
    print(solve(arr , ql , qr) , end="")

if __name__ == "__main__":
    main()
