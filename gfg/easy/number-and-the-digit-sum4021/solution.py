class Solution:
    def numberCount(self, n, k):
        # code here
        def digit_sum(num):
            total = 0
            while num > 0:
                total += num % 10
                num //= 10
            return total

        low, high = 1, n
        ans = n + 1

        while low <= high:
            mid = (low + high) // 2

            if mid - digit_sum(mid) >= k:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return n - ans + 1