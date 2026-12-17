from math import gcd
class Solution:
    def gcd(self, arr: list[int]) -> int:
        # code here
        res = arr[0]

        for num in arr[1:]:
            res = gcd(res, num)

            if res == 1:
                return 1

        return res