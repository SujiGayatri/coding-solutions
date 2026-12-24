# cook your dish here
t = int(input())
for i in range(t):
    a, b, c, x = map(int, input().split())

    if max(a + b, b + c, a + c) >= x:
        print("YES")
    else:
        print("NO")