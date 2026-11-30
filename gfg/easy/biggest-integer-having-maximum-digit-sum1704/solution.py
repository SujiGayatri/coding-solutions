class Solution:
    def findMax(self, n):
        # code here
        s = str(n)
        candidates = [n]

        for i in range(len(s)):
            if s[i] != '0':
                candidate = s[:i] + str(int(s[i]) - 1) + '9' * (len(s) - i - 1)
                candidates.append(int(candidate))

        return max(candidates, key=lambda x: (sum(int(d) for d in str(x)), x))