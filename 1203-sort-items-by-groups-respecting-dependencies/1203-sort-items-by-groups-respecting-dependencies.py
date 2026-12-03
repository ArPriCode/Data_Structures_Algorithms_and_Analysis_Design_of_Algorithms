from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        def topo(nodes, graph, indegree):
            q = deque([x for x in nodes if indegree[x] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []
        
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * m
        
        for v in range(n):
            for u in beforeItems[v]:
                item_graph[u].append(v)
                item_indegree[v] += 1
                
                if group[u] != group[v]:
                    group_graph[group[u]].append(group[v])
                    group_indegree[group[v]] += 1
                    
        item_order = topo(range(n), item_graph, item_indegree)
        if not item_order:
            return []
            
        group_order = topo(range(m), group_graph, group_indegree)
        if not group_order:
            return []
            
        group_items = defaultdict(list)
        for item in item_order:
            group_items[group[item]].append(item)
            
        ans = []
        for g in group_order:
            ans.extend(group_items[g])
            
        return ans