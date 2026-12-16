# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

# You are given an integer array nums.
# You are allowed to replace at most one element in the array with any other integer value of your choice.
# Return the length of the longest non-decreasing subarray that can be obtained after performing at most one replacement.
# An array is said to be non-decreasing if each element is greater than or equal to its previous one (if it exists).

# Example 1:
# Input: nums = [1,2,3,1,2]
# Output: 4
# Explanation:
# Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].
# The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

# Example 2:
# Input: nums = [2,2,2,2,2]
# Output: 5
# Explanation:
# All elements in nums are equal, so it is already non-decreasing and the entire nums forms a subarray of length 5.

# Constraints:
# 1 <= nums.length <= 105
# -109 <= nums[i] <= 109​​​​​​​

class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # the minimum length is 2, this would occure in an array of all the same values or an array of all decreasing

        # group the array into blocks of non-decreasing. Each block should have a count of the length and also keep track of the seporation between them (where the non-decreasing breaks)
        #   this break is importaint, if the break is of length 1, then the 2 blocks can be combined, if the break is more than 1, then the length of the block can become one longer (+1)

        n = len(nums)
        if n <= 2:
            return n

        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Can block sizes be increased by 1
        ans = max(max(pref), max(suff))
        if ans < n:
            ans += 1

        # Check if two groups can be combined by altering the gap
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + suff[i + 1] + 1)

        return ans