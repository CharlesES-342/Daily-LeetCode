# 3732. Maximum Product of Three Elements After One Replacement

# You are given an integer array nums.
# You must replace exactly one element in the array with any integer value in the range [-105, 105] (inclusive).
# After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.
# Return an integer denoting the maximum product achievable.

# Example 1:
# Input: nums = [-5,7,0]
# Output: 3500000
# Explanation:
# Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.

# Example 2:
# Input: nums = [-4,-2,-1,-3]
# Output: 1200000
# Explanation:
# Two ways to achieve the maximum product include:
# [-4, -2, -3] → replace -2 with 105 → product = (-4) * 105 * (-3) = 1200000.
# [-4, -1, -3] → replace -1 with 105 → product = (-4) * 105 * (-3) = 1200000.
# The maximum product is 1200000.

# Example 3:
# Input: nums = [0,10,0]
# Output: 0
# Explanation:
# There is no way to replace an element with another integer and not have a 0 in the array. Hence, the product of all three elements will always be 0, and the maximum product is 0.

# Constraints:
# 3 <= nums.length <= 105
# -105 <= nums[i] <= 105

class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # there are a few optimal combinations
        #   2 smallest (if they are negative) and (10^5)
        #   1 smallest, 1 largest and(-10^5)
        #   2 largest and (10^5)
        # consider having positives and negatives in combinations for the min and max values
        #   general signs dont need matter because ou can always change it using the (+ or -) version of the original

        nums.sort()
        bound = 10**5

        # 1. two smallest elements (e.g. two negatives) * (+10^5)
        two_smallest_pos = nums[0] * nums[1]

        # 3. two largest elements (e.g. two positives) * (+10^5)
        two_largest_pos = nums[-1] * nums[-2]

        # 2. smallest (negative) * largest (positive) * (-10^5)
        mixed_signs_neg_bound = nums[0] * nums[-1]

        return max(abs(two_smallest_pos), abs(two_largest_pos), abs(mixed_signs_neg_bound)) *bound