import math
class Solution:
    def lcmOfArray(self, a):
        # code here
        lcm = 1

        for num in a:
            lcm = (lcm * num) // math.gcd(lcm, num)

        return lcm        