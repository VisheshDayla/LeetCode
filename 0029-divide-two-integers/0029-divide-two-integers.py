class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -(2**31) and divisor == -1:
            return 2**31 - 1

        n = abs(dividend)
        k = abs(divisor)
        count = 0

        while n >= k:
            x, cnt = k, 1
            while n >= x + x:
                x += x
                cnt += cnt
            n -= x
            count += cnt

        if (dividend > 0) and (divisor > 0):
            return count

        elif (dividend < 0) and (divisor < 0) :
            return count 
            
        else:
            return -count
        