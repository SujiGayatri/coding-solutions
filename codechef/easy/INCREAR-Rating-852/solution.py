# cook your dish here
t = int(input())
for i in range(t):
    x, y = map(int, input().split())

    if x <= y:
        print(y - x)
    else:
        diff = x - y
        print(diff // 2 + 2 * (diff % 2))