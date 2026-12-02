# cook your dish here
t = int(input())
for i in range(t):
    a, b, m = map(int, input().split())

    clockwise = abs(a - b)
    anticlockwise = m - clockwise

    print(min(clockwise, anticlockwise))