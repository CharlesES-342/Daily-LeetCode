# 3872. Longest Arithmetic Sequence After Changing At Most One Element

# You are given an integer array nums.
# A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.
# You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.
# Return an integer denoting the maximum length of the arithmetic subarray you can select.

# Example 1:
# Input: nums = [9,7,5,10,1]
# Output: 5
# Explanation:
# Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
# Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.

# Example 2:
# Input: nums = [1,2,6,7]
# Output: 3
# Explanation:
# Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
# Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.

# Constraints:
# 4 <= nums.length <= 105
# 1 <= nums[i] <= 105

class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # the differences between the values is constant

        # go through the list
        # find length of longest sub-array ending at the current index i
        # find the length of the longest sub-array starting from i
        # for every i, see if changing this element allows you to combine the neighbouring arrays, if so, combine them

        n = len(nums)
        if n <= 2:
            return n

        l = [1] * n
        r = [1] * n

        # Base Case: any 2 elements is a sub-array of length 2
        l[1] = 2
        r[n - 2] = 2

        # Pre-compute left
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                l[i] = l[i - 1] + 1
            else:
                l[i] = 2

        # Pre-compute right
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                r[i] = r[i + 1] + 1
            else:
                r[i] = 2

        # No change needed, or change one element just past either end of a run
        ans = min(n, max(l) + 1)

        # Try changing the element i (only interior elements have both neighbours)
        for i in range(1, n - 1):
            # the new value of nums[i] must sit exactly halfway between its neighbours
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 != 0:
                continue  # would need a non-integer value
            common_difference = diff // 2

            # check this common difference is the gap and allows for combining the 2 groups

            # left block (ending at i-1) only joins in if its own difference matches
            left = 1
            if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == common_difference:
                left = l[i - 1]

            # right block (starting at i+1) only joins in if its own difference matches
            right = 1
            if i + 2 < n and nums[i + 2] - nums[i + 1] == common_difference:
                right = r[i + 1]

            # allowed combination of the group:
            # left block + the changed element + right block
            ans = max(ans, left + 1 + right)

        return ans