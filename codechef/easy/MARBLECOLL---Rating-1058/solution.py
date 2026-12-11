# cook your dish here
for i in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    m = min(a)
    print(sum(min(x, 2 * m) for x in a))