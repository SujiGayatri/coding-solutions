class Solution:
    def maxAdj(self, arr):
        # code here
        
        ans = []

        for i in range(len(arr) - 1):
            ans.append(max(arr[i], arr[i + 1]))
        return ans