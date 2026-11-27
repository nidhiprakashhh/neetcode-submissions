class Solution:
    def isHappy(self, n: int) -> bool:
        
        slow = n
        fast = self.sumOfSquares(n)

        while slow != fast:
            slow = self.sumOfSquares(slow)
            fast = self.sumOfSquares(fast)
            fast = self.sumOfSquares(fast)

        if fast == 1:
            return True
        else:
            return False

    def sumOfSquares(self, n):
        res = 0
        while n:
            digit = n % 10
            digit = digit ** 2
            res += digit
            n = n // 10

        return res




        

        