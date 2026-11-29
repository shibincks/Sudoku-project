import tkinter as tk
from tkinter import messagebox

from validation_engine import validate_grid, is_solved
from logical_solver import apply_next_logical_move, solve_logically
from backtracking import solve_backtracking


class SudokuApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Sudoku Analysis Engine")
        self.root.resizable(False, False)

        self.entries = []
        self.grid = [[0 for _ in range(9)] for _ in range(9)]

        self.eliminations = {}
        self.initial_grid = None

        self.create_interface()


    # ==================================================
    # INTERFACE
    # ==================================================

    def create_interface(self):

        board_frame = tk.Frame(
            self.root,
            padx=10,
            pady=10
        )

        board_frame.pack()

        for row in range(9):

            row_entries = []

            for col in range(9):

                entry = tk.Entry(
                    board_frame,
                    width=2,
                    font=("Arial", 20),
                    justify="center"
                )

                entry.grid(
                    row=row,
                    column=col,
                    padx=(2 if col % 3 == 0 else 1),
                    pady=(2 if row % 3 == 0 else 1)
                )

                row_entries.append(entry)

            self.entries.append(row_entries)

        # Buttons
        button_frame = tk.Frame(self.root, pady=10)
        button_frame.pack()

        buttons = [
            ("Validate", self.validate),
            ("Next Move", self.next_move),
            ("Solve Logically", self.solve_logical),
            ("Solve", self.solve_full),
            ("Reset", self.reset)
        ]

        for label, command in buttons:

            tk.Button(
                button_frame,
                text=label,
                command=command,
                padx=5
            ).pack(side=tk.LEFT, padx=3)

        # Status/explanation
        self.status_label = tk.Label(
            self.root,
            text="Enter a Sudoku puzzle.",
            wraplength=450,
            justify="left",
            padx=10,
            pady=10
        )

        self.status_label.pack()


    # ==================================================
    # GRID HANDLING
    # ==================================================

    def read_grid(self):

        grid = []

        for row in range(9):

            values = []

            for col in range(9):

                text = self.entries[row][col].get().strip()

                if text == "":
                    values.append(0)

                elif text.isdigit() and len(text) == 1:
                    values.append(int(text))

                else:
                    raise ValueError(
                        f"Invalid value at R{row + 1}C{col + 1}."
                    )

            grid.append(values)

        self.grid = grid

        return grid


    def display_grid(self, grid):

        for row in range(9):
            for col in range(9):

                entry = self.entries[row][col]

                entry.delete(0, tk.END)

                if grid[row][col] != 0:
                    entry.insert(0, str(grid[row][col]))


    def reset(self):

        for row in range(9):
            for col in range(9):

                self.entries[row][col].delete(0, tk.END)

        self.grid = [[0 for _ in range(9)] for _ in range(9)]
        self.eliminations = {}

        self.status_label.config(
            text="Grid cleared."
        )


    # ==================================================
    # VALIDATION
    # ==================================================

    def validate(self):

        try:
            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror("Input Error", str(error))
            return

        result = validate_grid(grid)

        if result["valid"]:

            self.status_label.config(
                text="Grid is valid so far."
            )

        else:

            self.status_label.config(
                text="\n".join(result["errors"])
            )


    # ==================================================
    # NEXT LOGICAL MOVE
    # ==================================================

    def next_move(self):

        try:
            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror("Input Error", str(error))
            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.config(
                text="\n".join(result["errors"])
            )

            return

        result = apply_next_logical_move(
            grid, self.eliminations
        )

        if result["status"] != "progress":

            self.status_label.config(
                text=f"Status: {result['status']}"
            )

            return

        self.grid = result["grid"]
        self.eliminations = result["eliminations"]

        self.display_grid(self.grid)

        step = result["step"]

        if step["type"] == "placement":

            message = (
                f"R{step['row'] + 1}C{step['col'] + 1} "
                f"= {step['number']}\n"
            )

        else:

            message = "Candidate elimination\n"

        message += "Techniques: " + ", ".join(
            step["techniques"]
        )

        for explanation in step["explanations"]:
            message += "\n" + explanation

        self.status_label.config(text=message)


    # ==================================================
    # LOGICAL SOLVING
    # ==================================================

    def solve_logical(self):

        try:
            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror("Input Error", str(error))
            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.config(
                text="\n".join(result["errors"])
            )

            return

        result = solve_logically(grid)

        self.grid = result["grid"]
        self.eliminations = result.get("eliminations", {})

        self.display_grid(self.grid)

        self.status_label.config(
            text=(
                f"Logical solver status: {result['status']}\n"
                f"Steps: {len(result.get('steps', []))}"
            )
        )


    # ==================================================
    # BACKTRACKING SOLVING
    # ==================================================

    def solve_full(self):

        try:
            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror("Input Error", str(error))
            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.config(
                text="\n".join(result["errors"])
            )

            return

        result = solve_backtracking(grid)

        if result["status"] == "solved":

            self.grid = result["grid"]
            self.eliminations = {}

            self.display_grid(self.grid)

            self.status_label.config(
                text="Puzzle solved using backtracking."
            )

        else:

            self.status_label.config(
                text=f"Solver status: {result['status']}"
            )


# ======================================================
# START APPLICATION
# ======================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = SudokuApp(root)

    root.mainloop()