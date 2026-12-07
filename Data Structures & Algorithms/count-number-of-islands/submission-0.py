class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        DIRS = [(0,1),(0,-1),(1,0),(-1,0)]

        visited = set()
        islands = 0

        def dfs(r,c):
            visited.add((r,c))
            for dr, dc in DIRS:
                nr, nc = r +dr, c+dc
                if (
                    0<=nr<ROWS and 
                    0<=nc<COLS and
                    grid[nr][nc] == '1' and
                    (nr,nc) not in visited
                ):
                    dfs(nr,nc)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1' and (r,c) not in visited: 
                    islands +=1
                    dfs(r,c)
        return islands
        
        