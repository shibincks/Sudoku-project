from candidate_engine import get_all_candidates


# ======================================================
# NAKED SINGLES
# ======================================================

def find_naked_singles(grid, candidates):

    moves = []

    for (row, col), possible in candidates.items():

        if len(possible) == 1:

            number = next(iter(possible))

            moves.append({
                "type": "placement",
                "technique": "Naked Single",
                "row": row,
                "col": col,
                "number": number,
                "explanation": (
                    "This cell has only one possible candidate."
                )
            })

    return moves


# ======================================================
# HIDDEN SINGLES
# ======================================================

def find_hidden_singles_in_unit(
    grid, candidates, cells, unit_name
):

    moves = []

    for number in range(1, 10):

        possible_cells = []

        for row, col in cells:

            if grid[row][col] != 0:
                continue

            if number in candidates.get((row, col), set()):
                possible_cells.append((row, col))

        if len(possible_cells) == 1:

            row, col = possible_cells[0]

            moves.append({
                "type": "placement",
                "technique": "Hidden Single",
                "row": row,
                "col": col,
                "number": number,
                "unit": unit_name,
                "explanation": (
                    f"Number {number} can only fit in one cell "
                    f"in {unit_name}."
                )
            })

    return moves


def find_hidden_singles(grid, candidates):

    moves = []

    # Rows
    for row in range(9):

        cells = []

        for col in range(9):
            cells.append((row, col))

        moves.extend(
            find_hidden_singles_in_unit(
                grid, candidates, cells, f"Row {row + 1}"
            )
        )

    # Columns
    for col in range(9):

        cells = []

        for row in range(9):
            cells.append((row, col))

        moves.extend(
            find_hidden_singles_in_unit(
                grid, candidates, cells, f"Column {col + 1}"
            )
        )

    # Boxes
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):

            cells = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):
                    cells.append((row, col))

            moves.extend(
                find_hidden_singles_in_unit(
                    grid,
                    candidates,
                    cells,
                    f"Box ({box_row + 1}, {box_col + 1})"
                )
            )

    return moves


# ======================================================
# NAKED PAIRS
# ======================================================

def find_naked_pairs(grid, candidates):

    moves = []

    units = []

    # Rows
    for row in range(9):

        units.append({
            "name": f"Row {row + 1}",
            "cells": [(row, col) for col in range(9)]
        })

    # Columns
    for col in range(9):

        units.append({
            "name": f"Column {col + 1}",
            "cells": [(row, col) for row in range(9)]
        })

    # Boxes
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):

            cells = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):
                    cells.append((row, col))

            units.append({
                "name": f"Box ({box_row + 1}, {box_col + 1})",
                "cells": cells
            })

    # Search each unit
    for unit in units:

        cells = unit["cells"]
        unit_name = unit["name"]

        pair_cells = {}

        for row, col in cells:

            possible = candidates.get((row, col), set())

            if len(possible) == 2:

                pair = tuple(sorted(possible))

                if pair not in pair_cells:
                    pair_cells[pair] = []

                pair_cells[pair].append((row, col))

        # A pair must appear in exactly two cells
        for pair, locations in pair_cells.items():

            if len(locations) != 2:
                continue

            pair_numbers = set(pair)

            # Eliminate pair numbers from other cells in the unit
            for row, col in cells:

                if (row, col) in locations:
                    continue

                possible = candidates.get((row, col), set())

                removed = possible.intersection(pair_numbers)

                if removed:

                    moves.append({
                        "type": "elimination",
                        "technique": "Naked Pair",
                        "row": row,
                        "col": col,
                        "numbers": sorted(removed),
                        "unit": unit_name,
                        "explanation": (
                            f"The pair {pair} occupies two cells "
                            f"in {unit_name}, so these numbers can "
                            f"be removed from this cell."
                        )
                    })

    return moves