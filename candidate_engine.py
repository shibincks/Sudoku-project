DIGITS = set(range(1, 10))

def get_candidates(grid, row, col):

    if grid[row][col] != 0:
        return set()

    row_numbers = set(grid[row])

    column_numbers = {
        grid[r][col]
        for r in range(9)
    }

    #to find the numbers inside 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    box_numbers = set()

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            number = grid[r][c]
            box_numbers.add(number)

    used_numbers = row_numbers | column_numbers | box_numbers
    candidates = DIGITS - used_numbers

    return candidates



