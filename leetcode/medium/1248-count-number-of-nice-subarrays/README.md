# Count Number of Nice Subarrays

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers `nums` and an integer `k`. A continuous subarray is called  **nice**  if there are `k` odd numbers on it.

Return  *the number of  **nice**  sub-arrays*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,1,2,1,1], k = 3
Output: 2
Explanation: The only sub-arrays with 3 odd numbers are [1,1,2,1] and [1,2,1,1].

```

 **Example 2:** 

```
Input: nums = [2,4,6], k = 1
Output: 0
Explanation: There are no odd numbers in the array.

```

 **Example 3:** 

```
Input: nums = [2,2,2,1,2,2,1,2,2,2], k = 2
Output: 16

```

 

 **Constraints:** 

- 1 <= nums.length <= 50000
- 1 <= nums[i] <= 10^5
- 1 <= k <= nums.length

## Solution

**Language:** Python  
**Runtime:** 93 ms (beats 72.03%)  
**Memory:** 25.9 MB (beats 38.43%)  
**Submitted:** 2026-12-11T17:25:46.878Z  

```py
class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        prefix_count = {0: 1}
        current_sum = 0
        nice_subarrays = 0
        
        for num in nums:
            current_sum += (num % 2)
            if current_sum - k in prefix_count:
                nice_subarrays += prefix_count[current_sum - k]
            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1
            
        return nice_subarrays
```

---

[View on LeetCode](https://leetcode.com/problems/count-number-of-nice-subarrays/)