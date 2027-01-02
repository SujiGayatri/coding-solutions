# cook your dish here
t = int(input())
for j in range(t):
    n, m, k = map(int, input().split())

    passed = 0
    bonus = [0] * m

    for i in range(n):
        s = input()
        score = s.count('1')

        if score >= k:
            passed += 1

        elif score == k - 1:
            for j in range(m):
                if s[j] == '0':
                    bonus[j] += 1

    print(passed + max(bonus))