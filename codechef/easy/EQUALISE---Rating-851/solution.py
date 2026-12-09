# cook your dish here
t = int(input())
for i in range(t):
    a, b = map(int, input().split())

    while a % 2 == 0:
        a //= 2

    while b % 2 == 0:
        b //= 2

    if a == b:
        print("YES")
    else:
        print("NO")