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