class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {num: i for i, num in enumerate(nums)}
        for old, new in operations:
            index = d[old]
            nums[index] = new
            d[new] = index
            del d[old]

        return nums