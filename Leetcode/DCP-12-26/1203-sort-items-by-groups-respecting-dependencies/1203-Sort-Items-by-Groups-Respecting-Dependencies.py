from collections import deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        item_group = group[:]
        next_group_id = m
        for i in range(n):
            if item_group[i] == -1:
                item_group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for curr in range(n):
            g_curr = item_group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indeg[curr] += 1

                g_prev = item_group[prev]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_indeg[g_curr] += 1

        # 1. Topological sort on groups
        gq = deque(g for g in range(total_groups) if group_indeg[g] == 0)
        group_order: list[int] = []
        while gq:
            g = gq.popleft()
            group_order.append(g)
            for ng in group_adj[g]:
                group_indeg[ng] -= 1
                if group_indeg[ng] == 0:
                    gq.append(ng)

        if len(group_order) != total_groups:
            return []

        # 2. Global topological sort on all items, grouped by group id
        iq = deque(i for i in range(n) if item_indeg[i] == 0)
        group_items: list[list[int]] = [[] for _ in range(total_groups)]
        visited_items = 0

        while iq:
            u = iq.popleft()
            visited_items += 1
            group_items[item_group[u]].append(u)
            for v in item_adj[u]:
                item_indeg[v] -= 1
                if item_indeg[v] == 0:
                    iq.append(v)

        if visited_items != n:
            return []

        # 3. Assemble final answer following group_order
        ans: list[int] = []
        for g in group_order:
            ans.extend(group_items[g])

        return ans