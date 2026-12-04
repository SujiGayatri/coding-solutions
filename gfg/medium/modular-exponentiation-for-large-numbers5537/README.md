# Modular Exponentiation

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given three integers  **x**,  **n**, and  **M**, compute (x^n) % M, i.e., the remainder when  **x**  raised to the power  **n**  is divided by  **M**.

 **Examples:** 

```
Input: x = 3, n = 2, M = 4
Output: 1
Explanation: 32 % 4 = 9 % 4 = 1.

```

```
Input: x = 2, n = 6, M = 10
Output: 4
Explanation: 26 % 10 = 64 % 10 = 4.
```

 **Constraints:** 
1 ≤ x, n, M ≤ 109

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T16:57:51.177Z  

```py
class Solution:
	def powMod(self, x, n, M):
		# code here
		return pow(x, n, M)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/modular-exponentiation-for-large-numbers5537/1)