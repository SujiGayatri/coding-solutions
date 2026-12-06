# cook your dish here
t = int(input())
for i in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))

    a.sort()

    people = 0
    count = 0

    for x in a:
        people += x

        if people * (people - 1) // 2 <= m:
            count += 1
        else:
            break

    print(count)