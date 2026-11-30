# Max Digit Sum Number in 1 to n

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n**, find a number in the range from 1 to  **n** such that its digit sum is maximum. If there are multiple such numbers, return the largest of them.

 **Examples:** 

```
Input: n = 48
Output: 48
Explanation: There are two numbers with maximum digit sum = 12. The numbers are 48 and 39. Since 48 > 39, so 48 is the answer.
```

```
Input: n = 90
Output: 89
Explanation: 89 gives us the largest digit sum in the range from 1 to n. Hence the answer is 89. 
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T15:28:24.065Z  

```py
class Solution:
    def findMax(self, n):
        # code here
        s = str(n)
        candidates = [n]

        for i in range(len(s)):
            if s[i] != '0':
                candidate = s[:i] + str(int(s[i]) - 1) + '9' * (len(s) - i - 1)
                candidates.append(int(candidate))

        return max(candidates, key=lambda x: (sum(int(d) for d in str(x)), x))
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/biggest-integer-having-maximum-digit-sum1704/1)