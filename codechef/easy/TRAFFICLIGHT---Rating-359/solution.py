# cook your dish here
G, R, T = map(int, input().split())
cycle = G + R
remaining = T % cycle

if remaining < G:
    print("GREEN")
else:
    print("RED")