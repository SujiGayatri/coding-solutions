# PAWNRUSH - Rating 216

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Pawn Rush

Chef is practising chess endgames. A white pawn stands on row $R$ of an otherwise empty $8 \times 8$ chessboard. The rows are numbered $1$ to $8$ from White's side, so the pawn moves towards row $8$.

In one move, the pawn moves forward by one row. However, a pawn standing on row $2$ (its starting row) may instead move forward by  **two**  rows in that move.

Find the minimum number of moves the pawn needs to reach row $8$.

### Input Format
- The first and only line of input contains a single integer $R$ — the row the pawn stands on.
### Output Format

Output a single integer — the minimum number of moves the pawn needs to reach row $8$.

### Constraints
- $2 \leq R \leq 7$
### Sample 1:
Input
Output

```
7

```

```
1

```

### Explanation:

The pawn moves from row $7$ to row $8$ in one move.

### Sample 2:
Input
Output

```
2

```

```
5

```

### Explanation:

The pawn first moves two rows, from row $2$ to row $4$, and then one row at a time to rows $5$, $6$, $7$ and $8$. That is $5$ moves in total.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T16:09:05.556Z  

```py
# cook your dish here
R = int(input())
if R == 2:
    print(5)
else:
    print(8 - R)
```

---

[View on CodeChef](https://www.codechef.com/problems/PAWNRUSH)