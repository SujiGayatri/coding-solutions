# The k-th Lexicographical String of All Happy Strings of Length n

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

A **happy string** is a string that:

- consists only of letters of the set `['a', 'b', 'c']`.
- `s[i] != s[i + 1]` for all values of `i` from `1` to `s.length - 1` (string is 1-indexed).

For example, strings **"abc", "ac", "b"** and **"abcbabcbcb"** are all happy strings and strings **"aa", "baa"** and **"ababbc"** are not happy strings.

Given two integers `n` and `k`, consider a list of all happy strings of length `n` sorted in lexicographical order.

Return *the kth string* of this list or return an **empty string** if there are less than `k` happy strings of length `n`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 1, k = 3
Output: "c"
Explanation: The list ["a", "b", "c"] contains all happy strings of length 1. The third string is "c".

```

 **Example 2:** 

```
Input: n = 1, k = 4
Output: ""
Explanation: There are only 3 happy strings of length 1.

```

 **Example 3:** 

```
Input: n = 3, k = 9
Output: "cab"
Explanation: There are 12 different happy string of length 3 ["aba", "abc", "aca", "acb", "bab", "bac", "bca", "bcb", "cab", "cac", "cba", "cbc"]. You will find the 9th string = "cab"

```

 

 **Constraints:** 

- `1 <= n <= 10`
- `1 <= k <= 100`

## Solution

**Language:** Python  
**Runtime:** 50 ms (beats 40.00%)  
**Memory:** 29.9 MB (beats 7.25%)  
**Submitted:** 2026-12-17T16:48:34.623Z  

```py
class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        res = []

        def backtrack(s):
            if len(s) == n:
                res.append(s)
                return

            for ch in "abc":
                if not s or s[-1] != ch:
                    backtrack(s + ch)

        backtrack("")

        return res[k - 1] if len(res) >= k else ""
```

---

[View on LeetCode](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/)