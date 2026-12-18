class Solution:
    def isBinaryPalindrome(self, n):
        # code here
        binary = bin(n)[2:]
        return binary == binary[::-1]