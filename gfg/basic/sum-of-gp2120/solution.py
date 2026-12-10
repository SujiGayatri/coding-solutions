class Solution:
    def sumOfGP(self, n, a, r):
        #code here
        total = 0

        for i in range(n):
            total += a
            a *= r

        return total