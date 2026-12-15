class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = [[False for _ in range(len(grid[0]))] for i in range(len(grid))]
        res = 0
        dxs = [-1, 0, 1, 0]
        dys = [ 0,-1, 0, 1]
        def dfs(i, j):
            visited[i][j] = True
            if grid[i][j] == 0:
                return 0
            area = 1
            for dx, dy in zip(dxs, dys):
                newI = i+dx
                newJ = j+dy
                if newI >= len(grid) or newI < 0 or newJ >= len(grid[0]) or newJ<0:
                    continue
                if visited[newI][newJ]:
                    continue
                area += dfs(newI, newJ)
            return area

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if not visited[i][j]:
                    temp = dfs(i, j)
                    res = max(res, temp)
        return res
                