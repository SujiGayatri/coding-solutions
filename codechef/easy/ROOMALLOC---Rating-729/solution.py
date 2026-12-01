t = int(input())
for i in range(t):
    N = int(input())
    A = list(map(int, input().split()))

    rooms = 0
    for x in A:
        rooms += (x + 1) // 2

    print(rooms)