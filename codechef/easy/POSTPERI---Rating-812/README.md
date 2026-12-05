# POSTPERI - Rating 812

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Poster Perimeter

Chef wants to print out a poster on a  **rectangular**  piece of paper.

The piece of paper he uses cannot be too large, or his printer will be unable to handle it.
Specifically, the length of the rectangle must be an  *integer*  between $1$ and $N$ units, and the width must be an  *integer*  between $1$ and $M$ units.

Chef would like it if the perimeter of the paper is as close to $K$ as possible.
If Chef chooses the paper's dimensions optimally, find the  **minimum possible difference**  between the paper's perimeter and $K$.

Recall that the perimeter of a rectangle with length $l$ and width $w$ equals $2\cdot (l+w)$.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- The first and only line of input will contain three space-separated integers $N, M,$ and $K$ —— the maximum allowed length and width, and the target perimeter.
### Output Format

For each test case, output on a new line the minimum possible difference between the paper's perimeter and $K$.

### Constraints
- $1 \leq T \leq 100$
- $1 \leq N, M, K \leq 100$
### Sample 1:
Input
Output

```
4
5 5 12
3 4 5
2 1 9
34 45 1

```

```
0
1
3
3

```

### Explanation:

 **Test case $1$:**  The target perimeter is $12$, and the maximum allowed length and width are both $5$.
Chef can choose a length of $2$ and a width of $4$, leading to a perimeter of $2\cdot (2 + 4) = 12$.
So, the minimum difference from $12$ is $0$.

 **Test case $2$:**  The target perimeter is $5$. It can be shown that attaining a perimeter of exactly $5$ is impossible, but it's possible to reach $6$ instead (with length $1$ and width $2$, for example), which is only $1$ away from the target.

 **Test case $3$:**  The optimal perimeter is $6$, obtained by choosing length $2$ and width $1$. This has a difference of $|6 - 9| = 3$ away from the target, which is the best we can do.

 **Test case $4$:**  Choosing $l = w = 1$ gives a perimeter of $2\cdot (1 + 1) = 4$, which is the closest Chef can get to his target of $1$.
The difference is $|1 - 4| = 3$.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T18:11:53.043Z  

```py
# cook your dish here
t = int(input())
for i in range(t):
    N, M, K = map(int, input().split())

    ans = float('inf')

    for l in range(1, N + 1):
        for w in range(1, M + 1):
            perimeter = 2 * (l + w)
            diff = abs(perimeter - K)
            ans = min(ans, diff)

    print(ans)
```

---

[View on CodeChef](https://www.codechef.com/problems/POSTPERI)