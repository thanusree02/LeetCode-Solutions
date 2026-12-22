class Solution(object):
    def findRedundantConnection(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        graph = {}
        def dfs(node,target, visited):
            if node == target:
                return True
            visited.add(node)
            for nei in graph[node]:
                if nei not in visited:
                    if dfs(nei,target,visited):
                        return True
            return False
        for u,v in edges:
            graph.setdefault(u,[])
            graph.setdefault(v,[])
            visited = set()
            if dfs(u,v,visited):
                return [u,v]
            graph[u].append(v)
            graph[v].append(u)
        return []
