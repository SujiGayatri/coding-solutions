# cook your dish here
t = int(input())
for i in range(t):
    n, k = map(int, input().split())

    if k <= n <= 2 * k:
        print("YES")
    else:
        print("NO")