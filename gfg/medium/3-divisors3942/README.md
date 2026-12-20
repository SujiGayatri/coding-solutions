# 3 Divisors

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array **queries[]**, where each element represents a query value n. For every n in the array, determine how many numbers less than or equal to n have exactly 3 divisors.

 **Examples:** 

```
Input: queries[] = [6]
Output: [1]
Explanation: There is only one number 4 which has exactly three divisors 1, 2 and 4 and less than equal to 6.
``` ```
Input: query[] = [3, 10]
Output: [0, 2]
Explanation: For query[0], the answer is 0. For query[1], there are two numbers 4 and 9 having exactly 3 divisors.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T16:42:36.717Z  

```py
from math import isqrt
class Solution:
    def threeDivisors(self, queries: list[int]) -> list[int]:
        # code here
        limit = isqrt(max(queries))

        prime = [True] * (limit + 1)
        prime[0] = prime[1] = False

        for i in range(2, isqrt(limit) + 1):
            if prime[i]:
                for j in range(i * i, limit + 1, i):
                    prime[j] = False

        prefix = [0] * (limit + 1)

        for i in range(1, limit + 1):
            prefix[i] = prefix[i - 1] + int(prime[i])

        return [prefix[isqrt(n)] for n in queries]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/3-divisors3942/1)