class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ROWS, COLS = len(image), len(image[0])
        DIRS = [(0,1),(0,-1),(1,0),(-1,0)]
        original_color = image[sr][sc]
        if original_color == color:
            return image
        def dfs(r,c):
            image[r][c] = color
            for dr, dc in DIRS:
                nr,nc = r+dr , c+dc
                if 0<=nr<ROWS and 0<=nc<COLS and image[nr][nc] == original_color:
                    dfs(nr,nc)
        dfs(sr,sc)
        return image

