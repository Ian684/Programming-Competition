move = [[-1 , 0] , [0 , 1] , [1 , 0] , [0 , -1]]
dirs = ["north" , "east" , "south" , "west"]

def shoot(name , bot , arr , pos , r , c):
    x , y , d , power , ll , cd = bot[name]
    ans = set()

    while ll > 0:
        dx , dy = move[d]
        x += dx
        y += dy

        if x < 0 or x >= r or y < 0 or y >= c:break

        now = arr[x][y]

        if now == '#':break

        if now == '/':
            d = [1 , 0 , 3 , 2][d]
            continue

        if now == '\\':
            d = [3 , 2 , 1 , 0][d]
            continue

        ll -= 1

        if (x , y) in pos:
            for p in pos[(x , y)]:
                if p[0] != name[0]:
                    ans.add(p)
            break

    return ans

def solve(r , c , arr , bot , cmd , s):
    save = {}
    total = max(len(cmd[i]) for i in cmd)

    for t in range(total):
        pos = {}
        check = set()

        for name in bot:
            x , y , d , power , ll , cd = bot[name]

            if t < len(cmd[name]):
                now = cmd[name][t]

                if now == 'L':
                    d = (d+3)%4
                elif now == 'R':
                    d = (d+1)%4

                dx , dy = move[d]
                nx , ny = x+dx , y+dy

                if 0 <= nx < r and 0 <= ny < c:
                    if arr[nx][ny] not in ['#' , '/' , '\\']:
                        x , y = nx , ny

                        if arr[x][y][0] == 'c':
                            power += 10
                            ll += 1
                            save[name] = [x , y , d , power]
                            check.add((x , y))

            bot[name] = [x , y , d , power , ll , cd]

            if (x , y) not in pos:
                pos[(x , y)] = []
            pos[(x , y)].append(name)

        for x , y in check:
            arr[x][y] = '.'

        hit = {}
        dead = set()
        win = {}

        for name in bot:
            hit[name] = set()
            win[name] = 0

            if bot[name][5] != 0:continue

            hit[name] = shoot(name , bot , arr , pos , r , c)

            x , y = bot[name][0] , bot[name][1]

            for p in pos[(x , y)]:
                if p[0] != name[0]:
                    hit[name].add(p)

        done = set()

        for a in hit:
            for b in hit[a]:
                if (a , b) in done:continue

                done.add((a , b))

                if a in hit[b]:
                    done.add((b , a))

                    p1 = bot[a][3]
                    p2 = bot[b][3]

                    if p1 > p2:
                        dead.add(b)
                        win[a] += 1

                    elif p1 < p2:
                        dead.add(a)
                        win[b] += 1

                    else:
                        dead.add(a)
                        dead.add(b)

                else:
                    dead.add(b)
                    win[a] += 1

        for name in bot:
            if bot[name][5] > 0:
                bot[name][5] -= 1

            if win[name] > 0:
                bot[name][3] += win[name]*5
                bot[name][5] = s

        for name in dead:
            if name not in save:
                del bot[name]
                continue

            x , y , d , power = save[name]
            ll = bot[name][4]

            bot[name] = [x , y , d , power , ll , s]

    if not bot:
        print(0 , end="")
        return

    ans = sorted(bot , key=lambda x:(-bot[x][3] , x))
    print(ans[0] , bot[ans[0]][3] , end="")

def main():
    r , c = map(int , input().split())

    arr = []
    bot = {}
    cmd = {}

    for i in range(r):
        arr.append(input().split())

    ll , s = map(int , input().split())
    names = input().split()

    for name in names:
        cmd[name] = input().strip()

    for i in range(r):
        for j in range(c):
            if arr[i][j] in names:
                bot[arr[i][j]] = [i , j , 0 , 0 , ll , 0]
                arr[i][j] = '.'

    for i in range(len(names)):
        name , d = input().split()
        bot[name][2] = dirs.index(d)

    solve(r , c , arr , bot , cmd , s)

if __name__ == "__main__":
    main()
