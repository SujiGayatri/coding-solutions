# First Letter to Appear Twice

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` consisting of lowercase English letters, return  *the first letter to appear  **twice***.

 **Note** :

- A letter a appears twice before another letter b if the second occurrence of a is before the second occurrence of b.
- s will contain at least one letter that appears twice.

 

Original
Python3
 **Example 1:** 

```
Input: s = "abccbaacz"
Output: "c"
Explanation:
The letter 'a' appears on the indexes 0, 5 and 6.
The letter 'b' appears on the indexes 1 and 4.
The letter 'c' appears on the indexes 2, 3 and 7.
The letter 'z' appears on the index 8.
The letter 'c' is the first letter to appear twice, because out of all the letters the index of its second occurrence is the smallest.

```

 **Example 2:** 

```
Input: s = "abcdd"
Output: "d"
Explanation:
The only letter that appears twice is 'd' so we return 'd'.

```

 

 **Constraints:** 

- 2 <= s.length <= 100
- s consists of lowercase English letters.
- s has at least one repeated letter.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 5.07%)  
**Memory:** 19.2 MB (beats 28.13%)  
**Submitted:** 2026-12-03T16:57:46.682Z  

```py
class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen = set()
        for ch in s:
            if ch in seen:
                return ch
            seen.add(ch)
```

---

[View on LeetCode](https://leetcode.com/problems/first-letter-to-appear-twice/)