class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        top_sort = []
        visiting = set() # Checks for cycles
        visited = set() # Checks so same nodes are not reprocessed

        adj_list = defaultdict(list)
        for u, v in edges:
            adj_list[v].append(u)

        def dfs(node, visiting, visited):
            if node in visiting:
                return False
            if node in visited:
                return True
            
            visited.add(node)
            visiting.add(node)
            for neighbor in adj_list[node]:
                if dfs(neighbor, visiting, visited) == False:
                    return False
            visiting.pop()
            top_sort.append(node)
            return True

        for node in range(n):
            if dfs(node, visiting, visited) == False:
                return []
        return top_sort