# GCD of Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]** consisting of positive integers, find the GCD of all the elements in the array.

 **Examples:** 

```
Input: arr = [1, 2, 3]
Output: 1
Explanation: GCD of 1, 2 and 3 is 1.
``` ```
Input: arr = [2, 4, 6, 8]
Output: 2
Explanation: GCD of all the numbers is 2.
```

## Solution

**Language:** Python  
**Runtime:** 0.07 s  
**Memory:** N/A  
**Submitted:** 2026-12-17T16:48:42.604Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/gcd-of-array0614/1)