import heapq

n , m = 0 , 0
arr = []
start = []
target = 0
door = {}
switch = 0
move = [[0 , 1] , [0 , -1] , [1 , 0] , [-1 , 0]]

def solve():
    q = []
    dist = {}

    x , y = start
    dist[(x , y , 0)] = 0
    heapq.heappush(q , (0 , x , y , 0))

    while q:
        now , x , y , mask = heapq.heappop(q)

        if now != dist[(x , y , mask)]:continue

        if arr[x][y] == 'X' and mask & 63 == target:
            return now

        for dx , dy in move:
            nx , ny = x+dx , y+dy

            if nx < 0 or nx >= n:continue
            if ny < 0 or ny >= m:continue

            c = arr[nx][ny]
            if c == '#':continue

            nm = mask
            cost = 1

            if 'a' <= c <= 'f':
                nm |= 1 << (ord(c)-97)

            elif 'A' <= c <= 'F':
                if not mask & (1 << (ord(c)-65)):continue

            elif '1' <= c <= '3':
                nm ^= 1 << (int(c)+5)

            elif c == '!':
                if mask & switch != switch:continue

            elif c == '^':
                cost = 3

            elif c == '*':
                if mask & 512:continue
                nm |= 512
                cost = 2

            elif c in door:
                a , b = door[c]

                if (nx , ny) == a:
                    nx , ny = b
                else:
                    nx , ny = a

            nt = now+cost
            state = (nx , ny , nm)

            if nt < dist.get(state , 1 << 60):
                dist[state] = nt
                heapq.heappush(q , (nt , nx , ny , nm))

    return -1

def main():
    global n , m , arr , start , target , door , switch

    n , m = map(int , input().split())

    for i in range(n):
        arr.append(input())

    for i in range(n):
        for j in range(m):
            c = arr[i][j]

            if c == 'S':
                start = [i , j]

            elif 'a' <= c <= 'f':
                target |= 1 << (ord(c)-97)

            elif '1' <= c <= '3':
                switch |= 1 << (int(c)+5)

            elif c in 'PQRTUVWYZ':
                if c not in door:
                    door[c] = []
                door[c].append((i , j))

    print(solve() , end="")

if __name__ == "__main__":
    main()

