# Number and the Digit Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive value  **n**, find the count of numbers smaller than or equal to n such that the difference between the number and the sum of its digits is greater than or equal to a given value  **k.** 

 **Examples:** 

```
Input: n = 13, k = 2
Output: 4
Explanation: 10, 11, 12 and 13 satisfy the given condition, 10 - sumofdigit(10) = 9 >= 2, 11 - sumofdigit(11) = 9 >= 2, 12 - sumofdigit(12) = 9 >= 2, 13 - sumofdigit(13) = 9 >= 2.

```

```
Input: n = 10, k = 5
Output: 1
Explanation: Only 10 satisfies the given condition as, 10 - sumofdigit(10) = 9 >= 5
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T16:46:05.834Z  

```py
class Solution:
    def numberCount(self, n, k):
        # code here
        def digit_sum(num):
            total = 0
            while num > 0:
                total += num % 10
                num //= 10
            return total

        low, high = 1, n
        ans = n + 1

        while low <= high:
            mid = (low + high) // 2

            if mid - digit_sum(mid) >= k:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return n - ans + 1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/number-and-the-digit-sum4021/1)