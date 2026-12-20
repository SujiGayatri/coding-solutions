# cook your dish here
from collections import Counter
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    max_freq = max(Counter(a).values())

    print((max_freq + 1) // 2)