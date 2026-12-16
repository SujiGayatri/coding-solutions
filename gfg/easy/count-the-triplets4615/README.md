# Triplets Where One is Sum of Other Two

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]**, count the number of **distinct** triplets (a, b, c) such that:

-

a + b = c

-

Each triplet is counted **only once**, regardless of the order of a and b.

 **Examples:** 

```
Input: arr[] = [1, 5, 3, 2]
Output: 2 
Explanation: There are 2 triplets: 1 + 2 = 3 and 3 +2 = 5
``` ```
Input: arr[] = [2, 3, 4]
Output: 0
Explanation: No such triplet exits in the given array.
``` ```
Input: arr[] = [1, 2, 1, 1]
Output: 1
Explanation: Since we need to consider only distinct, we have only one triplet (1, 1, 2).
```

## Solution

**Language:** Python  
**Runtime:** 0.4 s  
**Memory:** N/A  
**Submitted:** 2026-12-16T15:44:46.689Z  

```py
class Solution:
	def countTriplet(self, arr):
		# code here
		from collections import Counter

        freq = Counter(arr)
        nums = sorted(freq.keys())
        count = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                a, b = nums[i], nums[j]

                if a == b and freq[a] < 2:
                    continue

                if a + b in freq:
                    count += 1
        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-the-triplets4615/1)