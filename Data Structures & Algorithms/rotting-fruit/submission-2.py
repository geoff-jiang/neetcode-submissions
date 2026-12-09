class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        total = 0
        queue = deque([])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2: 
                    queue.append((r, c, 0))
                if grid[r][c] == 1:
                    total += 1
        res = 0
        while queue:
            cr, cc, time = queue.popleft()
            res = max(res, time)
            for x, y in DIRECTIONS: 
                nr = cr + x
                nc = cc + y
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1: 
                    queue.append((nr, nc, time + 1))
                    grid[nr][nc] = 2
                    total -= 1  

        return res if total == 0 else -1