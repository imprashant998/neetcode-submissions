class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        DIRS = [(0,1),(0,-1),(1,0),(-1,0)]
        max_area = 0
        visited = set()

        def dfs(r,c):
            visited.add((r,c))
            area = 1
            for dr, dc in DIRS:
                nr, nc = r+dr, c+dc
                if (
                    0<=nr<ROWS and
                    0<=nc<COLS and
                    grid[nr][nc] == 1 and
                    (nr,nc) not in visited
                ):
                    area+= dfs(nr,nc)
            return area
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visited:
                    max_area = max(max_area,dfs(r,c))
        return max_area

