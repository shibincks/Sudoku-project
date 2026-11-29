from technique_engine import (
    find_naked_singles,
    find_hidden_singles,
    find_naked_pairs
)


TECHNIQUE_DETECTORS = [
    find_naked_singles,
    find_hidden_singles,
    find_naked_pairs
]


TECHNIQUE_PRIORITY = {
    "Naked Single": 1,
    "Hidden Single": 2,
    "Naked Pair": 3
}


def get_all_deductions(grid, candidates):

    # --------------------------------------------------
    # 1. COLLECT
    # --------------------------------------------------

    all_moves = []

    for detector in TECHNIQUE_DETECTORS:

        moves = detector(grid, candidates)

        all_moves.extend(moves)


    # --------------------------------------------------
    # 2. MERGE DUPLICATES
    # --------------------------------------------------

    unified = {}

    for move in all_moves:

        if move["type"] == "placement":

            key = (
                "placement",
                move["row"],
                move["col"],
                move["number"]
            )

        else:

            key = (
                "elimination",
                move["row"],
                move["col"]
            )

        if key not in unified:

            unified[key] = {
                "type": move["type"],
                "row": move["row"],
                "col": move["col"],
                "techniques": [],
                "explanations": [],
                "units": [],
                "numbers": set()
            }

            if move["type"] == "placement":
                unified[key]["number"] = move["number"]

        deduction = unified[key]

        if move["technique"] not in deduction["techniques"]:
            deduction["techniques"].append(move["technique"])

        if move["explanation"] not in deduction["explanations"]:
            deduction["explanations"].append(move["explanation"])

        if "unit" in move:
            if move["unit"] not in deduction["units"]:
                deduction["units"].append(move["unit"])

        if move["type"] == "elimination":
            deduction["numbers"].update(move["numbers"])


    # --------------------------------------------------
    # 3. CONVERT SETS TO LISTS
    # --------------------------------------------------

    for move in unified.values():

        if move["type"] == "elimination":
            move["numbers"] = sorted(move["numbers"])


    # --------------------------------------------------
    # 4. DETECT CONFLICTING PLACEMENTS
    # --------------------------------------------------

    cell_placements = {}

    for move in unified.values():

        if move["type"] != "placement":
            continue

        cell = (move["row"], move["col"])

        if cell not in cell_placements:
            cell_placements[cell] = []

        cell_placements[cell].append(move)


    conflicts = []

    for cell, placements in cell_placements.items():

        numbers = set(
            move["number"] for move in placements
        )

        if len(numbers) > 1:

            conflicts.append({
                "cell": cell,
                "numbers": sorted(numbers)
            })


    # --------------------------------------------------
    # 5. FILTER CONFLICTS
    # --------------------------------------------------

    conflict_cells = [
        conflict["cell"] for conflict in conflicts
    ]

    filtered = []

    for move in unified.values():

        cell = (move["row"], move["col"])

        if cell in conflict_cells:
            continue

        filtered.append(move)


    # --------------------------------------------------
    # 6. RANK
    # --------------------------------------------------

    for move in filtered:

        move["priority"] = min(
            TECHNIQUE_PRIORITY[technique]
            for technique in move["techniques"]
        )

        move["techniques"].sort(
            key=lambda technique: TECHNIQUE_PRIORITY[technique]
        )


    # --------------------------------------------------
    # 7. SORT
    # --------------------------------------------------

    filtered.sort(
        key=lambda move: (
            move["priority"],
            move["row"],
            move["col"],
            move.get("number", 0),
            move.get("numbers", [])
        )
    )


    return {
        "deductions": filtered,
        "conflicts": conflicts
    }