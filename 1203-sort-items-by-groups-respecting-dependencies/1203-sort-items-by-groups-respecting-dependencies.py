from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        item_group = group[:]
        next_group = m
        for i in range(n):
            if item_group[i] == -1:
                item_group[i] = next_group
                next_group += 1

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(set)
        group_indegree = [0] * next_group

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                g_prev = item_group[prev]
                g_curr = item_group[curr]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_indegree[g_curr] += 1

        def topo_sort(nodes: int, adj: dict, indegree: list[int]) -> list[int]:
            q = deque([i for i in range(nodes) if indegree[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == nodes else []

        sorted_groups = topo_sort(next_group, group_adj, group_indegree)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(n, item_adj, item_indegree)
        if not sorted_items:
            return []

        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[item_group[item]].append(item)

        result = []
        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result