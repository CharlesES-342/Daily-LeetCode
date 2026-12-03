# 1203. Sort Items by Groups Respecting Dependencies

# There are n items each belonging to zero or one of m groups where group[i] is the group that the i-th item belongs to and it's equal to -1 if the i-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.
# Return a sorted list of the items such that:
# The items that belong to the same group are next to each other in the sorted list.
# There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).
# Return any solution if there is more than one solution and return an empty list if there is no solution.

# Example 1:
# Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
# Output: [6,3,4,1,5,2,0,7]

# Example 2:
# Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
# Output: []
# Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.

# Constraints:
# 1 <= m <= n <= 3 * 104
# group.length == beforeItems.length == n
# -1 <= group[i] <= m - 1
# 0 <= beforeItems[i].length <= n - 1
# 0 <= beforeItems[i][j] <= n - 1
# i != beforeItems[i][j]
# beforeItems[i] does not contain duplicates elements.

'''
Due to time constrains of today with interviews and other things, I got genini.ai to create this code.
This follows the formation of 2 graphs based on different rules. Form these directed graphs,
one for ordering groups and the other for ordering the tiems within them. Then, using Kahan's Algorithm,
re-order the items. Order by each item_order and iterate through group_order and append the items in each
group in their topologically sorted order.
'''

from collections import defaultdict, deque
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        # Give each ungrouped item (-1) its own unique group ID
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        group_adj = defaultdict(list)
        group_indegree = [0] * total_groups

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        # Build dependency edges for items and cross-group edges for groups
        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group:
                    group_adj[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj, indegree, num_nodes):
            queue = deque(node for node in range(num_nodes) if indegree[node] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(group_adj, group_indegree, total_groups)
        if not group_order:
            return []

        item_order = topo_sort(item_adj, item_indegree, n)
        if not item_order:
            return []

        # Group items while preserving their topological order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result