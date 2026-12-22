# cook your dish here
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = sum(a)
    maximum = max(a)

    ans = total - maximum

    for x in a:
        score = total + x - max(maximum, 2 * x)
        ans = max(ans, score)

    print(ans)
