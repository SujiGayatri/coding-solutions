# Sum of fifth powers of the first n natural numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer n, find the sum of the fifth powers of the first n natural numbers.

 **Examples:** 

```
Input: n = 2
Output: 33
Explanation: The sum is calculated as 15+25=1+32=33.
``` ```
Input: n = 3
Output: 276
Explanation: The sum is calculated as 15+25+35=1+32+243=276.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:52:25.546Z  

```py
class Solution:
    def sumOfFifthPowers(self, n: int) -> int:
        # code here
        total = 0
        for i in range(1, n + 1):
            total += i ** 5
        return total        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-fifth-powers-of-the-first-n-natural-numbers3415/1)