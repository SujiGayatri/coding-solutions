class Solution:
    def minMaxDifference(self, num: int) -> int:
        s = str(num)
        max_num = s
        for digit in s:
            if digit != '9':
                max_num = s.replace(digit, '9')
                break
        min_num = s.replace(s[0], '0')

        return int(max_num) - int(min_num)