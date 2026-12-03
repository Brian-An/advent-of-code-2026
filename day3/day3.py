with open("input.txt") as f:
    data = [line.strip() for line in f]

def num_squares(grid):
    ROWS, COLS = len(grid), len(grid[0])
    points = set()
    squares = 0
    
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j] == "#":
                points.add((i, j))

    for row in range(ROWS):
        columns = [col for col in range(COLS) if (row, col) in points]

        for i in range(len(columns)):
            for j in range(i + 1, len(columns)):
                left = columns[i]
                right = columns[j]
                side = right - left
                bottom_row = row + side

                if (bottom_row, left) in points and (bottom_row, right) in points:
                    squares += 1

    return squares

print(num_squares(data))

def num_squares_rotated(grid):
    ROWS, COLS = len(grid), len(grid[0])
    points = set()
    squares = 0
    
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j] == "#":
                points.add((i, j))

    trees = list(points)

    for i in range(len(trees)):
        row1, col1 = trees[i]

        for j in range(i + 1, len(trees)):
            row2, col2 = trees[j]
            dr = row2 - row1
            dc = col2 - col1

            for offset_row, offset_col in ((dc, -dr), (-dc, dr)):
                corner1 = (row1 + offset_row, col1 + offset_col)
                corner2 = (row2 + offset_row, col2 + offset_col)

                if corner1 in points and corner2 in points:
                    squares += 1

    return squares // 4

print(num_squares_rotated(data))