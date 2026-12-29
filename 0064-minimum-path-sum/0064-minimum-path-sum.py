class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        dp = [[-1 for i in range(col)] for j in range(row)]

        def f(i,j):
            if i == row-1 and j == col-1:
                return grid[i][j]
            if i >= row or j >= col:
                return float('inf')
            if dp[i][j] != -1:
                return dp[i][j]
            right = grid[i][j] + f(i,j+1)
            down = grid[i][j] + f(i+1,j)
            dp[i][j] = min(right,down)
            return dp[i][j]
        
        return f(0,0)