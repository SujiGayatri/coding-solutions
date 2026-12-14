# Common Divisors

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given two positive integers  **a**  and  **b**, return the count of all positive integers that are divisors of both a and b.

 **Examples:** 

```
Input: a = 12, b = 24
Output: 6 
Explanation:The common divisors of 12 and 24 are 1, 2, 3, 4, 6, and 12. Hence, the answer is 6.

```

```
Input: a = 3, b = 17
Output: 1
Explanation: The only common divisor of 3 and 17 is 1. Hence, the answer is 1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T17:50:00.348Z  

```py
from math import gcd
class Solution:
    def commDiv(self, a, b):
        # code here 
        g = gcd(a, b)
        count = 0
        i = 1
        while i * i <= g:
            if g % i == 0:
                if i == g // i:
                    count += 1
                else:
                    count += 2
            i += 1

        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/common-divisors4712/1)