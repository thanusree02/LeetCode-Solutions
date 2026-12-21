class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        a = []
        graph = {}
        for i in range(numCourses):
            graph[i] = []
        for u,v in prerequisites:
            graph[v].append(u)
        def toplogical_sort(graph):
            d = {i:0 for i in range(len(graph))}
            for i in graph:
                for ch in graph[i]:
                    d[ch] += 1
            q =[]
            for i in d:
                if d[i] == 0:
                    q.append(i)
            ans = []
            while q:
                data = q.pop(0)
                ans.append(data)
                for i in graph[data]:
                    d[i] -= 1
                    if d[i] == 0:
                        q.append(i)
            if len(ans) != numCourses:
                return []
            return ans
             
        return toplogical_sort(graph)
        

        