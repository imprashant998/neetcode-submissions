class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        DIRS = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1
        visited = {(0,0)}
        queue = deque([(0,0)])
        shortest_path = 1

        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()
                if (r,c)== (ROWS-1,COLS-1):
                    return shortest_path
                for dr,dc in DIRS:
                    nr,nc = r+dr, c+dc
                    if (0<=nr<ROWS and 
                        0<=nc<COLS and
                        grid[nr][nc] == 0 and
                        (nr,nc) not in visited
                    ):
                        visited.add((nr,nc))
                        queue.append((nr,nc))
            shortest_path +=1
        return -1
                