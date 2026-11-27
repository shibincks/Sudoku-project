from candidate_engine import get_candidates


def find_naked_single(grid):
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                candidates = get_candidates(grid, row, col)

                if len(candidates) == 1:
                    number = list(candidates)[0]
                    move = {
                        "technique": "Naked Single",
                        "row": row,
                        "col": col,
                        "number": number,
                        "explanation": "This cell has only one possible candidate."
                    }
                    return move
    return None

if __name__ == "__main__":

    grid = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    result = find_naked_single(grid)

    print(result)