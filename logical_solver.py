from candidate_engine import get_all_candidates
from deduction_manager import get_all_deductions
from validation_engine import validate_grid, is_solved


def apply_deduction(grid, candidates, eliminations, deduction):

    row = deduction["row"]
    col = deduction["col"]

    if deduction["type"] == "placement":

        number = deduction["number"]

        if grid[row][col] != 0:
            return False

        if number not in candidates.get((row, col), set()):
            return False

        grid[row][col] = number

        # Remove elimination records for the filled cell
        eliminations.pop((row, col), None)

        return True

    elif deduction["type"] == "elimination":

        cell = (row, col)

        if grid[row][col] != 0:
            return False

        current_candidates = candidates.get(cell, set())

        numbers_to_remove = set(deduction["numbers"])

        # Only remove candidates that currently exist
        numbers_to_remove = numbers_to_remove.intersection(
            current_candidates
        )

        if not numbers_to_remove:
            return False

        if cell not in eliminations:
            eliminations[cell] = set()

        eliminations[cell].update(numbers_to_remove)

        remaining = current_candidates - numbers_to_remove

        if not remaining:
            return False

        return True

    return False


def get_next_logical_step(grid, eliminations=None):

    if eliminations is None:
        eliminations = {}

    working_grid = [row[:] for row in grid]
    working_eliminations = {
        cell: values.copy()
        for cell, values in eliminations.items()
    }

    history = []

    while True:

        validation = validate_grid(working_grid)

        if not validation["valid"]:

            return {
                "status": "invalid",
                "grid": working_grid,
                "eliminations": working_eliminations,
                "history": history,
                "errors": validation["errors"]
            }

        if is_solved(working_grid):

            return {
                "status": "solved",
                "grid": working_grid,
                "eliminations": working_eliminations,
                "history": history
            }

        candidates = get_all_candidates(
            working_grid,
            working_eliminations
        )

        # No candidates for an empty cell = contradiction
        for cell, possible in candidates.items():

            if not possible:

                return {
                    "status": "contradiction",
                    "grid": working_grid,
                    "eliminations": working_eliminations,
                    "history": history,
                    "cell": cell
                }

        result = get_all_deductions(
            working_grid, candidates
        )

        if result["conflicts"]:

            return {
                "status": "conflict",
                "grid": working_grid,
                "eliminations": working_eliminations,
                "history": history,
                "conflicts": result["conflicts"]
            }

        deductions = result["deductions"]

        if not deductions:

            return {
                "status": "stuck",
                "grid": working_grid,
                "eliminations": working_eliminations,
                "history": history
            }

        deduction = deductions[0]

        # Automatically process eliminations internally
        if deduction["type"] == "elimination":

            changed = apply_deduction(
                working_grid,
                candidates,
                working_eliminations,
                deduction
            )

            if not changed:

                return {
                    "status": "error",
                    "grid": working_grid,
                    "eliminations": working_eliminations,
                    "history": history,
                    "message": "Elimination could not be applied."
                }

            history.append({
                "type": "elimination",
                "row": deduction["row"],
                "col": deduction["col"],
                "numbers": deduction["numbers"][:],
                "techniques": deduction["techniques"][:],
                "explanations": deduction["explanations"][:],
                "units": deduction["units"][:]
            })

            # Recalculate after the elimination
            continue

        # Return a placement for the GUI or solver
        return {
            "status": "move_available",
            "deduction": deduction,
            "grid": working_grid,
            "eliminations": working_eliminations,
            "history": history
        }


def apply_next_logical_move(grid, eliminations=None):

    if eliminations is None:
        eliminations = {}

    result = get_next_logical_step(grid, eliminations)

    if result["status"] != "move_available":

        return result

    deduction = result["deduction"]

    working_grid = result["grid"]
    working_eliminations = result["eliminations"]

    candidates = get_all_candidates(
        working_grid, working_eliminations
    )

    changed = apply_deduction(
        working_grid,
        candidates,
        working_eliminations,
        deduction
    )

    if not changed:

        return {
            "status": "error",
            "message": "The deduction could not be applied."
        }

    history = result["history"]

    history.append({
        "type": "placement",
        "row": deduction["row"],
        "col": deduction["col"],
        "number": deduction["number"],
        "techniques": deduction["techniques"][:],
        "explanations": deduction["explanations"][:],
        "units": deduction["units"][:]
    })

    return {
        "status": "progress",
        "grid": working_grid,
        "eliminations": working_eliminations,
        "history": history,
        "step": history[-1]
    }


def solve_logically(grid):

    working_grid = [row[:] for row in grid]
    eliminations = {}
    steps = []

    while True:

        result = apply_next_logical_move(
            working_grid, eliminations
        )

        if result["status"] != "progress":

            return {
                "status": result["status"],
                "grid": working_grid,
                "eliminations": eliminations,
                "steps": steps,
                "details": result
            }

        working_grid = result["grid"]
        eliminations = result["eliminations"]

        # The result history already contains the newly
        # processed eliminations and the applied placement.
        steps.extend(result["history"])


def get_next_deduction(grid, eliminations=None):

    result = get_next_logical_step(grid, eliminations)

    if result["status"] == "move_available":

        return {
            "status": "move_available",
            "deduction": result["deduction"],
            "eliminations": result["eliminations"],
            "history": result["history"]
        }

    return result