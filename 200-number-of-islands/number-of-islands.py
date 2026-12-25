class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        count=0

        def islands(x,y):
            if x<0 or y<0 or x>=row or y>=col or grid[x][y] == "0":
                return
            
            grid[x][y] = "0"

            islands(x+1,y)
            islands(x-1,y)
            islands(x,y+1)
            islands(x,y-1)

        for x in range(row):
            for y in range(col):
                if grid[x][y] == "1":
                    islands(x,y)
                    count+=1

        return count
 