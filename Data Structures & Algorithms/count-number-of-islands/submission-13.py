class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()
        DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def bfs(r, c):
            queue = deque()
            queue.append((r, c))
            visited.add((r, c))

            while queue:
                cr, cc = queue.popleft()

                for x, y in DIRECTIONS:
                    nr = cr + x
                    nc = cc + y
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == "1" and (nr, nc) not in visited:
                        queue.append((nr, nc))
                        visited.add((nr, nc))
            return 
                

        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)
                    res += 1
        return res 

            

                            

