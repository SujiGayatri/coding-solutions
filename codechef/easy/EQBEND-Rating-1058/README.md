# EQBEND - Rating 1058

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Beginnings and Endings

An array $A$ of length $N$ is called *good* if its first element is equal to its last element, i.e. if $A_1 = A_N$ (using $1$-indexing).

You are given an array $A$ of length $N$. In one move, you can swap two **adjacent** elements of $A$, i.e. choose an index $i$ ($1 \le i \lt N$) and $\text{swap}(A_i, A_{i+1})$.

Find the **minimum** number of moves needed to make the array $A$ *good*.

If it's impossible to make $A$ *good* no matter what, print $-1$ instead.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input.
- The first line of each test case contains a single integer $N$ — the length of the array.
- The second line contains $N$ space-separated integers $A_1, \ldots, A_N$.
### Output Format

For each test case, output on a new line the answer:

- $-1$, if it's not possible to make the array *good* by swapping adjacent elements.
- The minimum number of adjacent swaps needed to make the array *good* otherwise.
### Constraints
- $1 \leq T \leq 100$
- $2 \leq N \leq 100$
- $1 \le A_i \le 100$
### Sample 1:
Input
Output
```
4
4
1 2 3 1
4
1 2 3 4
6
1 2 3 1 2 3
7
5 6 7 8 8 2 4

```
```
0
-1
2
5

```
### Explanation:

 **Test case $1$:** The first and last elements are already equal. No operations are needed, the answer is $0$.

 **Test case $2$:** No matter how many swaps are made, it's impossible to convert $[1, 2, 3, 4]$ to an array with equal first and last elements. So, the answer is $-1$.

 **Test case $3$:** Starting from $[1, 2, 3, 1, 2, 3]$, one optimal sequence of operations is:

- Choose $i = 1$, swapping $A_1$ and $A_2$. The array becomes $[2, 1, 3, 1, 2, 3]$.
- Choose $i = 5$, swapping $A_5$ and $A_6$. The array becomes $[2, 1, 3, 1, 3, 2]$.
- The first and last elements are now equal.

It can be verified that using fewer than two swaps is not enough; so the answer is $2$.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T17:15:57.090Z  

```py
# cook your dish here
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    first = {}
    ans = float('inf')

    for i in range(n):
        if a[i] in first:
            moves = first[a[i]] + (n - 1 - i)
            ans = min(ans, moves)
        else:
            first[a[i]] = i

    print(-1 if ans == float('inf') else ans)
```

---

[View on CodeChef](https://www.codechef.com/problems/EQBEND)