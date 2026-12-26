# LCM of Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **a[]** of **n** numbers, find the Least Common Multiple (LCM) of all the elements of the array. The LCM of an array is the smallest number that is divisible by every element of the array.

 **Examples:** 

```
Input: a[] = [1, 2, 8, 3]
Output: 24
Explanation: LCM of 1, 2, 8 and 3 is 24 since 24 is the smallest number divisible by all of them.
``` ```
Input: a[] = [1, 8]
Output: 8
Explanation: LCM of 1 and 8 is 8 since 8 is the smallest number divisible by both.

```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T17:04:38.002Z  

```py
import math
class Solution:
    def lcmOfArray(self, a):
        # code here
        lcm = 1

        for num in a:
            lcm = (lcm * num) // math.gcd(lcm, num)

        return lcm        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/lcm-of-given-array-elements3919/1)