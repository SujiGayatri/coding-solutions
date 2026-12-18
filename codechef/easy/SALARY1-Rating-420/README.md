# SALARY1 - Rating 420

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Monthly Earnings

Chef earns a fixed base salary of $S$ rupees every month. In addition, he receives a bonus of $B$ rupees for every five-star rating he gets from customers. This month, Chef received $R$ five-star ratings. Find Chef's total **earnings** for the month.

### Input Format

A single line containing three space-separated integers:

- $S$ — Chef's base salary.
- $B$ — Bonus received for each five-star rating.
- $R$ — Number of five-star ratings received.
### Output Format

Print a single integer — Chef's total earnings.

### Constraints
- $1 \le S, B, R \le 10^4$
### Sample 1:
Input
Output
```
10000 250 12
```
```
13000
```
### Explanation:

Chef earns a base salary of $10000$ rupees and receives a bonus of $250 \times 12 = 3000$ rupees. Therefore, his total earnings are $10000 + 3000 = 13000$.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T18:09:36.423Z  

```py
# cook your dish here
S, B, R = map(int, input().split())
print(S + B * R)
```

---

[View on CodeChef](https://www.codechef.com/problems/SALARY1)