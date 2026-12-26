# Diagonal Sum in Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a square matrix **mat[][]**. Your task is to calculate the sum of its diagonals.

 **Note :** When matrix size is odd, there is center value which is counted twice in the diagonal sum.

 **Examples:** 

```
Input: mat[][] = [[1, 0, 1], [0, 1, 0], [1, 0, 1]]

Output: 6

``` ```
Input: mat[][] = [[1, 2], [3, 4]]
 
Output: 10
```

## Solution

**Language:** Python  
**Runtime:** 0.05 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T17:25:52.434Z  

```py
class Solution:
	def diagonalSum(self, mat: list[list[int]]) -> int:
		# code here
        n = len(mat)
        total = 0

        for i in range(n):
            total += mat[i][i] + mat[i][n - i - 1]

        return total		
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/diagonal-sum0158/1)