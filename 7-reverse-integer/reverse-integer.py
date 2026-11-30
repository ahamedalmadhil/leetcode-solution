class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT = -2**31        # -2147483648
        MAX_INT = 2**31 - 1     #  2147483647

        rev = 0
        # Python's // and % floor toward -infinity for negative numbers,
        # so take the sign and work on the magnitude first.
        sign = -1 if x < 0 else 1
        num = abs(x)

        while num != 0:
            digit = num % 10
            num //= 10

            # Check bounds before `rev * 10 + digit` can exceed 32-bit signed range
            if sign == 1:
                if rev > MAX_INT // 10 or (rev == MAX_INT // 10 and digit > 7):
                    return 0
            else:
                # Maximum magnitude allowed for negative 32-bit int is 2**31 (2147483648)
                if rev > (2**31) // 10 or (rev == (2**31) // 10 and digit > 8):
                    return 0

            rev = rev * 10 + digit

        return sign * rev