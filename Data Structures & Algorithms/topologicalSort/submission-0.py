from collections import defaultdict
class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        result = []
        # Build Adjacency List
        adj_list = defaultdict(list)
        for u, v in edges:
            adj_list[v].append(u)

        def dfs(node, visiting, visited):
            if node in visiting:
                return False
            if node in visited:
                return True
            
            visiting.add(node)
            for neighbor in adj_list[node]:
                if dfs(neighbor, visiting, visited) == False:
                    return False
            visiting.remove(node)
            visited.add(node)
            result.append(node)

            return True
        visiting = set()
        visited = set()
        for node in range(n):
            if not dfs(node, visiting, visited):
                return []
        return result