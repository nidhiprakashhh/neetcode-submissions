class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask # to keep it 32 bit
            b = carry & mask

        if a < max_int:
            return a
        else:
            return ~(a ^ mask)
        