class Solution:
    def smithNum(self, n):
        # code here 
        def digitSum(num):
            return sum(int(d) for d in str(num))

        originalSum = digitSum(n)
        factorSum = 0
        count = 0
        i = 2

        while i * i <= n:
            while n % i == 0:
                factorSum += digitSum(i)
                count += 1
                n //= i

            i += 1

        if n > 1:
            factorSum += digitSum(n)
            count += 1

        return count > 1 and originalSum == factorSum
