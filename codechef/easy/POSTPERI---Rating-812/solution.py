# cook your dish here
t = int(input())
for i in range(t):
    N, M, K = map(int, input().split())

    ans = float('inf')

    for l in range(1, N + 1):
        for w in range(1, M + 1):
            perimeter = 2 * (l + w)
            diff = abs(perimeter - K)
            ans = min(ans, diff)

    print(ans)