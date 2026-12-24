# cook your dish here
t = int(input())
for i in range(t):
    a, b, d = map(int, input().split())
    dist = abs(a - b)

    if d < dist:
        print(0)
    elif d == dist:
        print(dist + 1)
    elif (d - dist) % 2 == 0:
        print(2)
    else:
        print(0)