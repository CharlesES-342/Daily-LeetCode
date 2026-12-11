# 3983. Subsequence After One Replacement

# You are given two strings s and t consisting of lowercase English letters.
# You may choose at most one index in s and replace the character at that index with any lowercase English letter.
# Return true if it is possible to make s a subsequence of t; otherwise, return false.

# Example 1:
# Input: s = "cat", t = "chat"
# Output: true
# Explanation:
# Replace s[1] from 'a' to 'h'. The resulting string is "cht".
# "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

# Example 2:
# Input: s = "plane", t = "apple"
# Output: false
# Explanation:
# The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
# Even after replacing any one character in s, it is impossible to make s a subsequence of t.

# Constraints:
# 1 <= s.length, t.length <= 105
# s and t consist only of lowercase English letters.

'''
Following the outlined structure of the hints...
'''

class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m, n = len(s), len(t)

        # is S too big?
        if m > n:
            return False

        def is_subseq(sub, target):
            i = j = 0
            while i < len(sub) and j < len(target):
                if sub[i] == target[j]:
                    i += 1
                j += 1
            return i == len(sub)

        # Hint 2: already a subsequence with zero replacements
        if is_subseq(s, t):
            return True

        # Hint 3: earliest index in t after matching s[0..i-1]
        earliest = [n] * m
        earliest[0] = -1
        prefix_idx = 0
        for j in range(n):
            if prefix_idx < m and s[prefix_idx] == t[j]:
                prefix_idx += 1
                if prefix_idx < m:
                    earliest[prefix_idx] = j

        # Hint 3: latest index in t before matching s[i+1..m-1]
        latest = [-1] * m
        latest[m - 1] = n
        suffix_idx = m - 1
        for j in range(n - 1, -1, -1):
            if suffix_idx >= 0 and s[suffix_idx] == t[j]:
                suffix_idx -= 1
                if suffix_idx >= 0:
                    latest[suffix_idx] = j

        # Hint 4: need at least one index in t between earliest[i] and latest[i]
        for i in range(m):
            if earliest[i] + 1 < latest[i]:
                return True

        return False