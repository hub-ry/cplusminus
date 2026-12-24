def pop_balloons(grid, row, col):
    # TODO:
    # 1. Validate bounds and that the starting cell is a balloon ('B')
    if not grid:
        return grid
    mx = len(grid[0])
    my = len(grid)
    if row < 0 or row >= my or col < 0 or col >= mx:
        return grid
    if grid[row][col] != 'B':
        return grid
    
    # flood fill
    q = []
    q.append((row, col))
    
    while (q):
        r, c = q.pop(0)
        if grid[r][c] != 'B':
            continue
        row_list = list(grid[r])
        row_list[c] = '.'
        grid[r] = ''.join(row_list)
        # check the four neighbors
        # up
        if r - 1 >= 0 and r - 1 < my:
            q.append((r - 1, c))
        # down
        if r + 1 >= 0 and r + 1 < my:
            q.append((r + 1, c))
        # left
        if c - 1 >= 0 and c - 1 < mx:
            q.append((r, c - 1))
        # right
        if c + 1 >= 0 and c + 1 < mx:
            q.append((r, c + 1))
    
    return grid
