# 1992. Find All Groups of Farmland

# You are given a 0-indexed m x n binary matrix land where a 0 represents a hectare of forested land and a 1 represents a hectare of farmland.
# To keep the land organized, there are designated rectangular areas of hectares that consist entirely of farmland. These rectangular areas are called groups. No two groups are adjacent, meaning farmland in one group is not four-directionally adjacent to another farmland in a different group.
# land can be represented by a coordinate system where the top left corner of land is (0, 0) and the bottom right corner of land is (m-1, n-1). Find the coordinates of the top left and bottom right corner of each group of farmland. A group of farmland with a top left corner at (r1, c1) and a bottom right corner at (r2, c2) is represented by the 4-length array [r1, c1, r2, c2].
# Return a 2D array containing the 4-length arrays described above for each group of farmland in land. If there are no groups of farmland, return an empty array. You may return the answer in any order.

# Example 1:
# Input: land = [[1,0,0],[0,1,1],[0,1,1]]
# Output: [[0,0,0,0],[1,1,2,2]]
# Explanation:
# The first group has a top left corner at land[0][0] and a bottom right corner at land[0][0].
# The second group has a top left corner at land[1][1] and a bottom right corner at land[2][2].

# Example 2:
# Input: land = [[1,1],[1,1]]
# Output: [[0,0,1,1]]
# Explanation:
# The first group has a top left corner at land[0][0] and a bottom right corner at land[1][1].

# Example 3:
# Input: land = [[0]]
# Output: []
# Explanation:
# There are no groups of farmland.

# Constraints:
# m == land.length
# n == land[i].length
# 1 <= m, n <= 300
# land consists of only 0's and 1's.
# Groups of farmland are rectangular in shape.

class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        # top left and bottom right coordinates of each group
        #   these points cn be odered as the top left will always be smaller than those on the bottom right
        
        # go through the array
        #   once you have a farmland area, find the maximums (this point will always be a minimum)
        #   add this to the list
        #   mark this area as vissited (set to 0)
        #   search for the next area
        
        rows = len(land)
        cols = len(land[0])
        groups = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    r2, c2 = r, c

                    # Find the rightmost column of this rectangular group
                    while c2 + 1 < cols and land[r][c2 + 1] == 1:
                        c2 += 1

                    # Find the bottommost row of this rectangular group
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1

                    # Mark the entire rectangle as visited so it isn't processed again
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0

                    groups.append([r, c, r2, c2])

        return groups


'''
The main issues with this approach is the writing over of old locaitons as in the worst case, this looks over the whole array for the
area and then writes over it. Making an O(n^2) time complexity.
Rather than writing over old locations, a visited array can be used to then reduce the time coplexity
down to O(n) as each location is only visited once - trading off space for time.
'''

'''
Additionally, rather than clearing the rectangle, just check, for every locaiton, that it bordered a blank
space (same goes fro the end). This will also reduce the time complexity to O(n) as you only check if an item is
an edge case, and if it is an edge case (AKA a corner case) that you are wanting
'''
class Solution(object):
    def findFarmland(self, land):
        rows, cols = len(land), len(land[0])
        res = []
        # for every location
        for r in range(rows):
            for c in range(cols):
                # is it a field
                # is it a top left (borders nothing to the left or above)
                #   if it is not a field or is within another field, move to the next place
                if land[r][c] == 1 and (r == 0 or land[r-1][c] == 0) and (c == 0 or land[r][c-1] == 0):
                    # if it is a starting case (top left), then find the bottom right
                    br, bc = r, c
                    while br + 1 < rows and land[br + 1][c] == 1: # max right
                        br += 1
                    while bc + 1 < cols and land[br][bc + 1] == 1: #max down
                        bc += 1
                    # add this to the list of answers
                    res.append([r, c, br, bc])
        return res