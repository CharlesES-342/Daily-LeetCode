# 1201. Ugly Number III

# An ugly number is a positive integer that is divisible by a, b, or c.
# Given four integers n, a, b, and c, return the nth ugly number.

# Example 1:
# Input: n = 3, a = 2, b = 3, c = 5
# Output: 4
# Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.

# Example 2:
# Input: n = 4, a = 2, b = 3, c = 4
# Output: 6
# Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.

# Example 3:
# Input: n = 5, a = 2, b = 11, c = 13
# Output: 10
# Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.

# Constraints:
# 1 <= n, a, b, c <= 109
# 1 <= a * b * c <= 1018
# It is guaranteed that the result will be in range [1, 2 * 109].

import math

class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        # Euclid's gcd
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return x // gcd(x, y) * y

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        # Count of numbers <= k divisible by a, b or c (inclusion-exclusion)
        def count(k):
            return (k//a + k//b + k//c - k//ab - k//bc - k//ac + k//abc)

        # Binary search for the smallest k with count(k) >= n
        low, high = 1, 2 * 10**9
        while low < high:
            mid = (low + high) // 2
            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
    
'''
I didnt really understand whgat the hints were on about, so i inlisted some AI herlp:
The use of Binary search made sense to tind the location of the nth element, but the
ise of inclusion-extention confussed me as I didnt know what it was:
    - count alkl includsive groups without overlapping, so we can count the number of
    elements that are divisible by a, b, or c without double-counting those that are
    divisible by more than one of them.
    E.G. n is divisible by a and b, and it would be counted twice is added as such,
    so you check all conditions first to remove the overlap so n is only counted once.
'''