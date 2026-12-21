
class Solution(object):
    def eventualSafeNodes(self, graph):

        c = {}

        for i in range(len(graph)):
            c[i] = []

        d = {i: 0 for i in range(len(graph))}

        for u in range(len(graph)):
            for v in graph[u]:
                c[v].append(u)
                d[u] += 1

        q = []

        for i in d:
            if d[i] == 0:
                q.append(i)

        ans = []

        while q:
            data = q.pop(0)
            ans.append(data)

            for i in c[data]:
                d[i] -= 1
                if d[i] == 0:
                    q.append(i)

        return sorted(ans)


        