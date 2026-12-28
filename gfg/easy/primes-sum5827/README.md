# Check for Sum of 2 Primes

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number **n**, find if it can be expressed as sum of two prime numbers.

 **Examples:** 

```
Input: n = 34
Output: true 
Explanation: 34 = 3 + 31, and both 3 and 31 are prime numbers.

``` ```
Input: n = 23
Output: false
Explanation: 23 cannot be expressed as sum of two prime numbers.
```

## Solution

**Language:** Python  
**Runtime:** 1 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T17:10:26.438Z  

```py
class Solution:
    def isSumOfTwo(self, n):
        # code here
        if n < 4:
            return False

        prime = [True] * (n + 1)
        prime[0] = prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if prime[i]:
                for j in range(i * i, n + 1, i):
                    prime[j] = False

        for i in range(2, n // 2 + 1):
            if prime[i] and prime[n - i]:
                return True

        return False        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/primes-sum5827/1)