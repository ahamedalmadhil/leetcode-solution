class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        MIN_INT = -(2**31)       # -2147483648
        MAX_INT = 2**31 - 1      #  2147483647

        # Only overflow case: -2^31 / -1 = 2^31, which exceeds 32-bit signed max
        if dividend == MIN_INT and divisor == -1:
            return MAX_INT

        # Determine result sign: negative if signs differ
        negative = (dividend < 0) ^ (divisor < 0)

        # Work with positive magnitudes so shifting behaves predictably
        a = abs(dividend)
        b = abs(divisor)
        quotient = 0

        while a >= b:
            temp = b
            multiple = 1

            # Double `temp` and `multiple` as long as `temp * 2` fits inside `a`
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1

            a -= temp
            quotient += multiple

        return -quotient if negative else quotient