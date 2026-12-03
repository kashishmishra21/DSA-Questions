from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        total_groups = m

        # Step 2: Create graphs
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(total_groups)]

        item_indegree = [0] * n
        group_indegree = [0] * total_groups

        # Step 3: Build graphs
        for i in range(n):
            for j in beforeItems[i]:

                # Item dependency: j -> i
                item_graph[j].append(i)
                item_indegree[i] += 1

                # Group dependency
                if group[j] != group[i]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        # Step 4: Topological sort of groups
        group_order = self.topological_sort(
            group_graph, group_indegree
        )

        if len(group_order) != total_groups:
            return []

        # Step 5: Topological sort of items
        item_order = self.topological_sort(
            item_graph, item_indegree
        )

        if len(item_order) != n:
            return []

        # Step 6: Put items into their groups
        grouped_items = [[] for _ in range(total_groups)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Step 7: Arrange groups according to group order
        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result

    def topological_sort(self, graph, indegree):

        queue = deque()

        for i in range(len(indegree)):
            if indegree[i] == 0:
                queue.append(i)

        result = []

        while queue:
            node = queue.popleft()
            result.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return result