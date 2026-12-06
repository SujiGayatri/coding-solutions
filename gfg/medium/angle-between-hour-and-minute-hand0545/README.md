# Hour and Minute Hands Angle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string  **s** representing time in 24-hour format "HH:MM", compute the smallest angle in degrees between the hour and minute hands of an analog clock.

 

 **Examples:** 

```
Input: s = "06:00"
Output: 180.000
Explanation: When the time is 06:00, the angle between the hour and minute hands of the clock is 180.000 degrees.
```

```
Input: s = "03:15"
Output: 7.500
Explanation: When the time is 03:15, the angle between the hour and minute hands of the clock is 7.500 degrees.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T16:31:23.317Z  

```py
class Solution:
    def getAngle(self, s: str) -> float:
        # code here
        h, m = map(int, s.split(':'))

        hour_angle = (h % 12) * 30 + m * 0.5
        minute_angle = m * 6

        angle = abs(hour_angle - minute_angle)

        return min(angle, 360 - angle)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/angle-between-hour-and-minute-hand0545/1)