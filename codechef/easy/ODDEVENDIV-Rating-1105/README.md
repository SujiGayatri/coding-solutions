# ODDEVENDIV - Rating 1105

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Check Odd Even Divisors

You are given integers $A$ and $B$. You want to check if there exists some positive integer $N$ such that it has exactly $A$ odd divisors and exactly $B$ even divisors.

For example, $2$ has $1$ odd divisor (which is $1$), and $1$ even divisor (which is $2$). $8$ has $1$ odd divisor (which is $1$) and $3$ even divisors (which are $2, 4, 8$).

Is it possible? You only need to print $\text{Yes}$ or $\text{No}$ based on whether there exists some integer $N$, you do not need to print the value of $N$.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- The first and only line of input contains $2$ integers $A$ and $B$.
### Output Format

For each test case, output on a new line $\text{Yes}$ if there exists a valid integer $N$ and $\text{No}$ otherwise.

It is allowed to print each character in either case, i.e. $\text{YES}$, $\text{yes}$, $\text{yES}$ will all be accepted as a positive response.

### Constraints
- $1 \le T \le 10^4$
- $0 \le A, B \le 10^9$
### Sample 1:
Input
Output
```
5
1 0
0 1
1 1
1 3
3 2

```
```
Yes
No
Yes
Yes
No
```
### Explanation:

 **Test Case 1** : $N = 1$ satisfies the conditions.

 **Test Case 2** : All positive integers are divisible by $1$ and hence have at least $1$ odd divisor.

 **Test Case 3** : $N = 2$.

 **Test Case 4** : $N = 8$.

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T17:05:02.951Z  

```py
# cook your dish here
t = int(input())
for i in range(t):
    a, b = map(int, input().split())

    if a > 0 and b % a == 0:
        print("Yes")
    else:
        print("No")
```

---

[View on CodeChef](https://www.codechef.com/problems/ODDEVENDIV)