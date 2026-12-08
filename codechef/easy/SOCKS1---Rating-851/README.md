# SOCKS1 - Rating 851

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Valid Pair

Chef has three socks in his drawer. Each sock has one of $10$ possible colours, which are represented by integers between $1$ and $10$. Specifically, the colours of the socks are $A$, $B$, and $C$.

Chef has to wear two socks which have the same colour. Help Chef find out if that is possible or not.

### Input Format

The first and only line of the input contains three space-separated integers $A$, $B$ and $C$.

### Output Format

Print a single line containing the string `"YES"` if it is possible for Chef to wear two socks with the same colour or `"NO"` if it is impossible (without quotes). You may print each character of each string in uppercase or lowercase (for example, the strings "yEs", "yes", "Yes" and "YES" will all be treated as identical).

### Constraints
- $1 \leq A, B, C \leq 10$
### Subtasks

 **Subtask #1 (100 points):**  original constraints

### Sample 1:
Input
Output

```
5 4 3
```

```
NO
```

### Explanation:

Since there are no two socks with the same colour, Chef cannot wear a pair of socks with the same colour.

### Sample 2:
Input
Output

```
5 5 5
```

```
YES
```

### Explanation:

Since all three socks have the same colour, Chef can wear a pair of socks with the same colour.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T16:27:09.325Z  

```py
# cook your dish here
A, B, C = map(int, input().split())
if A == B or B == C or A == C:
    print("YES")
else:
    print("NO")
```

---

[View on CodeChef](https://www.codechef.com/problems/SOCKS1)