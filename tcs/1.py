
from copy import deepcopy

buy , sell = [] , []
cash , shares = [] , []
pending , saves = [] , []
last , turn , now , bps , sett = 0 , 0 , 0 , 0 , 0

def solve(p , side , price , q):
    global last , turn

    if side == 0:
        arr = sell
    else:
        arr = buy

    while q > 0 and arr:
        id , p2 , v , count = arr[0]

        if price != -1:
            if side == 0 and v > price:break
            if side == 1 and v < price:break

        if p == p2:
            arr.pop(0)
            continue

        num = min(q , count)
        value = v*num
        fee = value*bps//10000

        if side == 0:
            a , b = p , p2
        else:
            a , b = p2 , p

        shares[a] += num
        shares[b] -= num

        pending.append([now+1+sett , a , -value])
        pending.append([now+1+sett , b , value-fee])

        last = v
        turn += value-fee

        q -= num
        arr[0][3] -= num

        if arr[0][3] == 0:
            arr.pop(0)

    return q

def add(id , p , side , price , q):
    q = solve(p , side , price , q)
    if q == 0:return

    if side == 0:
        buy.append([id , p , price , q])
        buy.sort(key=lambda x:-x[2])
    else:
        sell.append([id , p , price , q])
        sell.sort(key=lambda x:x[2])

def main():
    global buy , sell , cash , shares , pending
    global last , turn , now , bps , sett

    n , t , last , bps , sett = map(int , input().split())
    cash = [0]+list(map(int , input().split()))
    shares = [0]*(t+1)

    id = 0
    for i in range(n):
        arr = list(map(int , input().split()))

        if arr[0] == 1:
            id += 1
            p , side , price , q = arr[1:]
            add(id , p , side , price , q)

        elif arr[0] == 2:
            p , side , q = arr[1:]
            solve(p , side , -1 , q)

        elif arr[0] == 3:
            for book in [buy , sell]:
                for j in range(len(book)):
                    if book[j][0] == arr[1]:
                        book.pop(j)
                        break

        elif arr[0] == 4:
            oid , price , q = arr[1:]
            check = False

            for side in range(2):
                if side == 0:
                    book = buy
                else:
                    book = sell

                for j in range(len(book)):
                    if book[j][0] != oid:continue

                    a , p , v , count = book[j]

                    if v == price and q <= count:
                        book[j][3] = q
                    else:
                        book.pop(j)
                        add(oid , p , side , price , q)

                    check = True
                    break

                if check:break

        elif arr[0] == 5:
            saves.append(deepcopy([
                buy , sell , cash , shares ,
                pending , last , turn , now
            ]))

        elif arr[0] == 6:
            if len(saves) == 0:continue

            buy , sell , cash , shares , pending , last , turn , now = saves.pop()

        elif arr[0] == 7:
            now += 1
            tmp = []

            for time , p , money in pending:
                if time == now:
                    cash[p] += money
                else:
                    tmp.append([time , p , money])

            pending = tmp

    ans = 0
    mod = 998244353

    for i in range(1 , t+1):
        money = cash[i]+shares[i]*last
        ans += i*(money%mod)

    print(turn , ans%mod , end="")

if __name__ == "__main__":
    main()

