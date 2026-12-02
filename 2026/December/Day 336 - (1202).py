# 1202. Smallest String With Swaps

# You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.
# You can swap the characters at any pair of indices in the given pairs any number of times.
# Return the lexicographically smallest string that s can be changed to after using the swaps.

# Example 1:
# Input: s = "dcab", pairs = [[0,3],[1,2]]
# Output: "bacd"
# Explaination: 
# Swap s[0] and s[3], s = "bcad"
# Swap s[1] and s[2], s = "bacd"

# Example 2:
# Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
# Output: "abcd"
# Explaination: 
# Swap s[0] and s[3], s = "bcad"
# Swap s[0] and s[2], s = "acbd"
# Swap s[1] and s[2], s = "abcd"

# Example 3:
# Input: s = "cba", pairs = [[0,1],[1,2]]
# Output: "abc"
# Explaination: 
# Swap s[0] and s[1], s = "bca"
# Swap s[1] and s[2], s = "bac"
# Swap s[0] and s[1], s = "abc"

# Constraints:
# 1 <= s.length <= 10^5
# 0 <= pairs.length <= 10^5
# 0 <= pairs[i][0], pairs[i][1] < s.length
# s only contains lower case English letters.

'''
Following the same idea as yesterday where all the values point to teh minimum for that chain,
then for every value, find where it is, follow the chain to the minimum (root) and assign it that value.
'''
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        # pre-compute the smallest swaps from the grid, since every value can be swapped any number of times, every element can become the smallest that that value can be, trace through and determine teh smallest value from all pairs
        #   for x in pairs, x -> y where y is the minimum of all answers. create a map of pointers to the smallest value based on the pairs

        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for a, b in pairs:
            union(a, b)

        # group the element with the same min value (whos all lead to the same smallest value) - like a chain
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        # assign each value with its smallest pair
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(indices, chars):
                res[i] = c

        return "".join(res)