# Nth Number Without 9

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a positive integer  **n** as string. Find  **nth**  natural number after removing all the numbers containing the digit  **9** and return it as string.

 **Examples:** 

```
Input: n = "8"
Output: "8"
Explanation: After removing natural numbers which contains digit 9, first 8 numbers are 1,2,3,4,5,6,7,8 and 8th number is 8.
```

```
Input: n = "9"
Output: "10"
Explanation: After removing natural numbers which contains digit 9, first 9 numbers are 1,2,3,4,5,6,7,8,10 and 9th number is 10.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T16:50:55.367Z  

```py
class Solution:
    def findNth(self, n: str) -> str:
        #code here
        n = int(n)
        ans = ""

        while n > 0:
            ans = str(n % 9) + ans
            n = n // 9

        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-natural-number/1)