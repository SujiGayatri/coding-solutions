# Numbers Divisible by Any of Two

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given three integers **n**, **a** and **b**, find sum of all numbers from **1** to **n** divisible by **a** or **b**, modulo **1e9+7**.

 **Examples:** 

```
Input: n = 6, a = 2, b = 3
Output: 15
Explanation: Numbers divisible by 2 or 3 in range [1, 6] are 2, 3, 4 and 6. Their sum is 15

``` ```
Input: n = 4, a = 1, b = 1
Output: 10
Explanation: Numbers divisible by 1 or 1 in range [1, 4] are 1, 2, 3 and 4. Their sum is 10.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T16:23:02.027Z  

```py
import math
class Solution:
    def sumOfSeries(self, n, a, b):
        # code here
        mod = 10**9 + 7

        def findSum(x):
            k = n // x
            return x * k * (k + 1) // 2

        lcm = (a * b) // math.gcd(a, b)

        return (findSum(a) + findSum(b) - findSum(lcm)) % mod       
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-the-series--141634/1)