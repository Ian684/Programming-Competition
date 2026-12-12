import sys
input = iter(sys.stdin.read().split()).__next__

def solve():
    arr = [
        [1 , 11 , 45 , 32],
        [2 , 0 , 40 , 0],
        [3 , 0 , 20 , 0],
        [4 , 21 , 4 , 21],
        [5 , 5 , 5 , 5],
        [6 , 0 , 0 , 0],
        [7 , 7 , 7 , 7],
        [8 , 0 , 8 , 0],
        [9 , 44 , 33 , 13],
        [10 , 0 , 0 , 0],
        [12 , 48 , 12 , 48],
        [14 , 17 , 35 , 47],
        [36 , 0 , 15 , 38],
        [16 , 27 , 29 , 37],
        [18 , 18 , 18 , 18],
        [19 , 42 , 0 , 0],
        [22 , 30 , 0 , 0],
        [23 , 39 , 0 , 0],
        [24 , 0 , 0 , 0],
        [25 , 0 , 0 , 0],
        [26 , 0 , 0 , 0],
        [28 , 28 , 28 , 28],
        [31 , 31 , 31 , 31],
        [34 , 34 , 34 , 34],
        [41 , 0 , 50 , 0],
        [43 , 0 , 43 , 0],
        [46 , 0 , 46 , 0],
        [49 , 49 , 49 , 49]
    ]

    table = {}

    for a in arr:
        for i in range(4):
            if a[i] == 0:continue
            table[a[i]] = []
            for j in range(4):
                table[a[i]].append(a[(i+j)%4])

    return table

def main():
    r = int(input())
    c = int(input())

    arr = []
    for i in range(r*c):
        arr.append(int(input()))

    k = int(input())
    k = (k-1)%4

    check = set()
    table = solve()
    ans = 0

    for i in arr:
        if i < 1 or i > 50:
            print(-1 , end="")
            return

        if i in check:
            print(-1 , end="")
            return

        check.add(i)
        ans += table[i][k]

    print(ans , end="")

if __name__ == "__main__":
    main()
