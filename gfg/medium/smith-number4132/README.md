# Smith Number

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a number n, find out whether this number is a Smith number or not. A Smith number is a composite number whose sum of digits is equal to the sum of digits of its prime factorization.

 **Examples:** 

```
Input: n = 648
Output: true
Explanation: 648 = 23*34, 6+4+8 = 2+2+2+3+3+3+3. And 648 is composite.
``` ```
Input: n = 762
Output: true
Explanation: 762 = 21 *31* 1271 is a Smith number because 7+6+2 = 2+3+(1+2+7) is composite.
``` ```
Input: n = 7
Output: false
Explanation: 7 is not a Smith number because 7 is not a composite.
```

 **Constraints:** 1 <= n <= 109

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T17:16:11.891Z  

```py
class Solution:
    def smithNum(self, n):
        # code here 
        def digitSum(num):
            return sum(int(d) for d in str(num))

        originalSum = digitSum(n)
        factorSum = 0
        count = 0
        i = 2

        while i * i <= n:
            while n % i == 0:
                factorSum += digitSum(i)
                count += 1
                n //= i

            i += 1

        if n > 1:
            factorSum += digitSum(n)
            count += 1

        return count > 1 and originalSum == factorSum

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/smith-number4132/1)