
class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        
        graph = {i: [] for i in range(numCourses)}

        for a,b in prerequisites:
            graph[b].append(a)

        def Toplogical_sort(graph):
            d = {i: 0 for i in range(len(graph))}

            for i in graph:
                for ch in graph[i]:
                    d[ch] += 1

            q = []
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
                return False

            return True

        return Toplogical_sort(graph)
