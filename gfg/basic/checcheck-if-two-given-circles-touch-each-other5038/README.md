# Check if Two Circles Intersect

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given two circles centered at (**x1**,  **y1**) and (**x2**,  **y2**) with radii  **r1** and  **r2** respectively, find whether the circles have at least one common point. 

 **Examples:** 

```
Input: x1=3, y1=4, r1=5, x2=14, y2=18, r2=8
Output: false
Explanation: The distance between the centers is greater than the sum of the radii, so the circles do not intersect.
```

```
Input: x1=3, y1=4, r1=5, x2=14, y2=18, r2=18
Output: true
Explanation: The circles intersect at two points, so they have common points.
```

 **Constraints:** 
-104<= x1, y1, x2, y2 <=104
1<= r1, r2 <=104

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-13T15:47:25.372Z  

```py
class Solution:
    def circleTouch(self, x1, y1, r1, x2, y2, r2):
        # code here
        d = (x2 - x1)**2 + (y2 - y1)**2
        return (r1 - r2)**2 <= d <= (r1 + r2)**2
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/checcheck-if-two-given-circles-touch-each-other5038/1)