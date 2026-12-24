# Strongest Neighbour

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an array **arr[]** consisting of positive integers. Return the maximum of all adjacent pairs in the array.

 **Examples:** 

```
Input: arr[] = [1, 2, 2, 3, 4, 5]
Output: [2, 2, 3, 4, 5]
Explanation: Maximum of arr[0] and arr[1] is 2, that of arr[1] and arr[2] is 2,... and so on.
``` ```
Input: arr[] = [5, 5]
Output: [5]
Explanation: We only have two elements so max of 5 and 5 is 5 only.
```

## Solution

**Language:** Python  
**Runtime:** 0.3 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T16:38:33.883Z  

```py
class Solution:
    def maxAdj(self, arr):
        # code here
        
        ans = []

        for i in range(len(arr) - 1):
            ans.append(max(arr[i], arr[i + 1]))
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/strongest-neighbour/1)