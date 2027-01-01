# Good Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A number is called a good number if every digit is strictly greater than the sum of all digits to its right.

Given two positive integers **l** and **r** defining a range, and a digit **d**, find all good numbers in the range **[l, r]** that do not contain the digit **d**.

 **Examples:** 

```
Input: l = 200, r = 700, d = 4
Output: [210, 310, 320, 510, 520, 521, 530, 531, 610, 620, 621, 630, 631, 632, 650]
Explanation: These are all the good numbers in [200, 700] that do not contain the digit 4.
``` ```
Input: l = 100, r = 500, d = 5
Output: [210, 310, 320, 410, 420, 421, 430]
Explanation: These are all the good numbers in [100, 500] that do not contain the digit 5.
```

## Solution

**Language:** Python  
**Runtime:** 9.62 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T17:15:22.559Z  

```py
class Solution:
    def goodNumbers(self, l, r, d):
        # code here
        result = []

        for num in range(l, r + 1):
            if str(d) in str(num):
                continue

            temp = num
            total = temp % 10
            temp //= 10
            good = True

            while temp > 0:
                digit = temp % 10

                if digit <= total:
                    good = False
                    break

                total += digit
                temp //= 10

            if good:
                result.append(num)

        return result        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/good-numbers4629/1)