def validate_grid(grid):

    errors = []

    if not isinstance(grid, list) or len(grid) != 9:
        return {
            "valid": False,
            "errors": ["Grid must contain exactly 9 rows."]
        }

    for row in range(9):

        if not isinstance(grid[row], list) or len(grid[row]) != 9:
            errors.append(f"Row {row + 1} must contain 9 cells.")
            continue

        for col in range(9):

            value = grid[row][col]

            if not isinstance(value, int) or isinstance(value, bool):
                errors.append(
                    f"R{row + 1}C{col + 1} must be an integer."
                )

            elif value < 0 or value > 9:
                errors.append(
                    f"R{row + 1}C{col + 1} must be between 0 and 9."
                )

    if errors:
        return {
            "valid": False,
            "errors": errors
        }

    # Check duplicates
    for row in range(9):

        values = [value for value in grid[row] if value != 0]

        if len(values) != len(set(values)):
            errors.append(f"Duplicate value in Row {row + 1}.")

    for col in range(9):

        values = []

        for row in range(9):
            value = grid[row][col]

            if value != 0:
                values.append(value)

        if len(values) != len(set(values)):
            errors.append(f"Duplicate value in Column {col + 1}.")

    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):

            values = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):

                    value = grid[row][col]

                    if value != 0:
                        values.append(value)

            if len(values) != len(set(values)):
                errors.append(
                    f"Duplicate value in box "
                    f"({box_row + 1}, {box_col + 1})."
                )

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


def is_solved(grid):

    if any(0 in row for row in grid):
        return False

    result = validate_grid(grid)

    return result["valid"]