# cook your dish here
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    seen = {a[0]}
    count = 0

    for i in range(1, n):
        if a[i] != a[i - 1] and a[i] in seen:
            count += 1

        seen.add(a[i])

    print(count)