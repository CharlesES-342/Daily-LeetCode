# 319. Bulb Switcher

# There are n bulbs that are initially off. You first turn on all the bulbs, then you turn off every second bulb.
# On the third round, you toggle every third bulb (turning on if it's off or turning off if it's on). For the ith round, you toggle every i bulb. For the nth round, you only toggle the last bulb.
# Return the number of bulbs that are on after n rounds.

# Example 1:
# Input: n = 3
# Output: 1
# Explanation: At first, the three bulbs are [off, off, off].
# After the first round, the three bulbs are [on, on, on].
# After the second round, the three bulbs are [on, off, on].
# After the third round, the three bulbs are [on, off, off]. 
# So you should return 1 because there is only one bulb is on.

# Example 2:
# Input: n = 0
# Output: 0

# Example 3:
# Input: n = 1
# Output: 1

# Constraints:
# 0 <= n <= 109

import math
class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        # consider tis as a binary array of bulbs (on/off)
        # the pattern after 2 rounds is 100100100... aka (100)* of langth n
        # then change the final bulb

        # how many groups of 3?
        # whats the remaineder, if it is not 1 +1 (else leave the value)
        #return len(n-1) // 3 if len(n-1) % 3 != 1 else len(n-1)//3 + 1
        return int(math.sqrt(n))