# Nth Even Fibonacci

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given a positive integer n, find the nth Even Fibonacci number.

 **Example :** 

```
Input: n = 1
Output: 2 
Explanation: 2 is the first even number in the fibonacci series.

```

```
Input: n = 2
Output: 8
Explanation: 8 is the second even number in the fibonacci series.
```

 **Constraints:** 
1<= n <= 15

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-11T17:25:30.398Z  

```py
class Solution:
    def nthEvenFibonacci (self, n):
        # code here 
        a, b = 0, 1
        count = 0

        while count < n:
            a, b = b, a + b

            if a % 2 == 0:
                count += 1

        return a
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-even-fibonacci-number1119/1)