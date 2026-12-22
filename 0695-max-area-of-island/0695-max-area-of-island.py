class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m = len(grid)
        n = len(grid[0])
        def dfs(i,j):
            if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == 0:
                return 0
            grid[i][j] = 0

            a = 1
            a += dfs(i+1,j)
            a += dfs(i-1,j)
            a += dfs(i,j+1)
            a += dfs(i,j-1)
            return a
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    area = dfs(i,j)
                    ans = max(ans, area)
        return ans
        