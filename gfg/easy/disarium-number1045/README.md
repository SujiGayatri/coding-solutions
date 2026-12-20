# Disarium Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number **n**, find if it is Disarium or not.

A number is called a Disarium number if the sum of its digits raised to the power of their respective positions is equal to the number itself.

 **Examples:** 

```
Input: 89
Output: true
Explanation: 81 + 92 = 8 + 81 = 89, which is equal to n. Therefore, 89 is a Disarium Number, so output is true.
``` ```
Input: 81
Output: false
Explanation: 81 + 12 = 8 + 1 = 9, which is not equal to n. Therefore, 81 is not a Disarium Number, so output is false.
```

## Solution

**Language:** Python  
**Runtime:** 0.11 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T16:54:19.241Z  

```py
class Solution:
    def isDisarium(self, n: int) -> bool:
        # code here
        total = 0

        for i, digit in enumerate(str(n), 1):
            total += int(digit) ** i

        return total == n
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/disarium-number1045/1)