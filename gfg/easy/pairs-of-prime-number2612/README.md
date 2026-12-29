# Prime Pairs with Limited Product

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Find all pairs (sets) of prime numbers **(p, q)** such that **p*q <= n**, where **n** is the given number.

 **Example 1:** 

```
Input: n = 4
Output: 2 2
Explanation: Pair (2, 2) which has both prime numbers as well as satisfying the condition 2*2 <= 4.

``` ```
Input: n = 8
Output: 2 2 2 3 3 2
Explanation: Pairs(2, 2), (2, 3) and (3, 2) which has both prime numbers and satisfying the given condition. 
```

 **Constraints:** 1 <= n <= 400

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T17:26:42.751Z  

```py
class Solution:
    def primePairs(self, n):
        def isPrime(num):
            if num < 2:
                return False

            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False

            return True

        primes = []
        for i in range(2, n + 1):
            if isPrime(i):
                primes.append(i)

        result = []

        for p in primes:
            for q in primes:
                if p * q <= n:
                    result.extend([p, q])
                else:
                    break

        return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/pairs-of-prime-number2612/1)