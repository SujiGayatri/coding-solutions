class Solution:
    def minTime(self, n: int, s1: int, s2: int) -> int:
        # code here
        if s1 > s2:
            s1, s2 = s2, s1

        ans = float('inf')

        for i in range(n + 1):
            ans = min(ans, max(i * s1, (n - i) * s2))
        return ans