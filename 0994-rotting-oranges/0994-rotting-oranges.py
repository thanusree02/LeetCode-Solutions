class Solution(object):
    def orangesRotting(self, grid):
        m = len(grid)
        n = len(grid[0])

        queue = []
        fresh = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        time = 0

        while queue and fresh > 0:
            for i in range(len(queue)):
                x, y = queue.pop(0)

                for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                    r = x + dx
                    c = y + dy

                    if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        queue.append((r, c))

            time += 1

        if fresh > 0:
            return -1

        return time