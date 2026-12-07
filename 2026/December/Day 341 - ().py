# 2086. Minimum Number of Food Buckets to Feed the Hamsters

# You are given a 0-indexed string hamsters where hamsters[i] is either:
# 'H' indicating that there is a hamster at index i, or
# '.' indicating that index i is empty.
# You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.
# Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

# Example 1:
# Input: hamsters = "H..H"
# Output: 2
# Explanation: We place two food buckets at indices 1 and 2.
# It can be shown that if we place only one food bucket, one of the hamsters will not be fed.

# Example 2:
# Input: hamsters = ".H.H."
# Output: 1
# Explanation: We place one food bucket at index 2.

# Example 3:
# Input: hamsters = ".HHH."
# Output: -1
# Explanation: If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.

# Constraints:
# 1 <= hamsters.length <= 105
# hamsters[i] is either'H' or '.'.

class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        # Hamster, Hamster, Hamster (or if there is one on an end boxed in), it is imposible - there is no empty adjacent space
        # else, place them to either optimise with Hanster, food, Hamster
        # or a peice of food for each Hamster

        # given all previos hansters are fed, aim to place the food after it to maximuse teh chances of it alo feeding the next Hanster
        # only place to the left if there is no other option (i-1)

        n = len(hamsters)
        buckets = set()
        count = 0

        for i in range(n):
            #check if there is food before (i-1)
                #   if not, dont worry about finding another
                #   if there is no food before, try and place it after, if it doesnt fit, it will go after
            if hamsters[i] != 'H':
                continue

            # Already fed by a bucket immediately to the left
            if (i - 1) in buckets:
                continue

            # Prefer placing right (i + 1) so it can also feed a hamster at i + 2
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets.add(i + 1)
                count += 1
            # Otherwise fall back to placing left (i - 1)
            elif i - 1 >= 0 and hamsters[i - 1] == '.':
                buckets.add(i - 1)
                count += 1
            else:
                # No adjacent empty spot available
                return -1

        return count