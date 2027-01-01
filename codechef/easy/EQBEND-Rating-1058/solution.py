# cook your dish here
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    first = {}
    ans = float('inf')

    for i in range(n):
        if a[i] in first:
            moves = first[a[i]] + (n - 1 - i)
            ans = min(ans, moves)
        else:
            first[a[i]] = i

    print(-1 if ans == float('inf') else ans)