class Solution:
    def calculateFutureValue(self, p, t, n, r):
        # code here
        return (p * (100 * n + r) ** (n * t)) // (100 * n) ** (n * t)