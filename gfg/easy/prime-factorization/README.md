# All Prime Factors in Sorted Order

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n** find the prime factorization of the number.

Note: Print the prime factors in non-decreasing order.

 **Examples:** 

```
Input: n = 100
Output: 2 2 5 5
Explanation: 100 = 2  *2*  5 * 5

```

```
Input: n = 27
Output: 3 3 3
Explanation: 27 = 3  *3*  3 
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T16:10:37.757Z  

```py
class Solution:
    def printPrimeFactorization(self, n):
        #code here
        i = 2
        while i * i <= n:
            while n % i == 0:
                print(i, end=" ")
                n //= i
            i += 1

        if n > 1:
            print(n, end=" ")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/prime-factorization/1)