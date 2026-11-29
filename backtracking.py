from candidate_engine import get_candidates
from validation_engine import validate_grid, is_solved


def solve_backtracking(grid):

    validation = validate_grid(grid)

    if not validation["valid"]:

        return {
            "status": "invalid",
            "grid": [row[:] for row in grid],
            "errors": validation["errors"]
        }

    working_grid = [row[:] for row in grid]

    def solve():

        # Find the empty cell with the fewest candidates
        best_cell = None
        best_candidates = None

        for row in range(9):
            for col in range(9):

                if working_grid[row][col] != 0:
                    continue

                candidates = get_candidates(
                    working_grid, row, col
                )

                if not candidates:
                    return False

                if best_candidates is None or len(candidates) < len(best_candidates):

                    best_cell = (row, col)
                    best_candidates = candidates

        # No empty cells
        if best_cell is None:
            return True

        row, col = best_cell

        for number in sorted(best_candidates):

            working_grid[row][col] = number

            if solve():
                return True

            working_grid[row][col] = 0

        return False

    success = solve()

    if success:

        return {
            "status": "solved",
            "grid": working_grid
        }

    return {
        "status": "unsolvable",
        "grid": working_grid
    }