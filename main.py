import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from validation_engine import validate_grid, is_solved
from logical_solver import apply_next_logical_move, solve_logically
from backtracking import solve_backtracking


# ==========================================================
# SETTINGS
# ==========================================================

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


BG = "#10141C"
CARD = "#191F2B"
CARD_HOVER = "#232C3B"
ACCENT = "#4C8DFF"
ACCENT_HOVER = "#3678E8"
TEXT = "#F1F5F9"
MUTED = "#9AA6B5"
GRID_COLOR = "#394252"
SELECT_COLOR = "#263F5C"
HIGHLIGHT_COLOR = "#1E2B3B"
USER_NUMBER_COLOR = "#66D9C1"


# ==========================================================
# PREMADE LEVELS
# ==========================================================

# A completed valid Sudoku used to construct the five presets.
# Each level removes an increasing number of clues.

SOLVED_GRID = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]


LEVELS = [
    {
        "name": "Level 1",
        "difficulty": "Beginner",
        "description": "A gentle introduction",
        "clues": 65
    },
    {
        "name": "Level 2",
        "difficulty": "Easy",
        "description": "Build your logical skills",
        "clues": 55
    },
    {
        "name": "Level 3",
        "difficulty": "Medium",
        "description": "Think a little deeper",
        "clues": 45
    },
    {
        "name": "Level 4",
        "difficulty": "Hard",
        "description": "Challenge your reasoning",
        "clues": 35
    },
    {
        "name": "Level 5",
        "difficulty": "Expert",
        "description": "A serious challenge",
        "clues": 25
    }
]


# ==========================================================
# MAIN APPLICATION
# ==========================================================

class SudokuApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Sudoku Analysis Engine")
        self.root.geometry("1100x850")
        self.root.minsize(950, 750)

        self.root.configure(fg_color=BG)

        self.grid = [[0 for _ in range(9)] for _ in range(9)]

        self.initial_grid = None
        self.entries = []

        self.eliminations = {}

        self.selected_cell = None

        self.current_mode = None
        self.current_level = None

        self.screen = None

        self.show_home()


    # ======================================================
    # SCREEN MANAGEMENT
    # ======================================================

    def clear_screen(self):

        if self.screen is not None:
            self.screen.destroy()

        self.screen = ctk.CTkFrame(
            self.root,
            fg_color=BG
        )

        self.screen.pack(
            fill="both",
            expand=True
        )


    # ======================================================
    # HOME SCREEN
    # ======================================================

    def show_home(self):

        self.clear_screen()

        container = self.screen

        title = ctk.CTkLabel(
            container,
            text="SUDOKU",
            font=("Arial", 48, "bold"),
            text_color=TEXT
        )

        title.pack(pady=(100, 5))

        subtitle = ctk.CTkLabel(
            container,
            text="ANALYSIS & SOLVING ENGINE",
            font=("Arial", 16),
            text_color=MUTED
        )

        subtitle.pack(pady=(0, 60))

        cards_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        cards_frame.pack()

        cards_frame.grid_columnconfigure(
            0,
            weight=1
        )

        cards_frame.grid_columnconfigure(
            1,
            weight=1
        )

        # LEVELS CARD

        levels_card = ctk.CTkFrame(
            cards_frame,
            width=350,
            height=260,
            corner_radius=20,
            fg_color=CARD
        )

        levels_card.grid(
            row=0,
            column=0,
            padx=20,
            pady=20
        )

        levels_card.pack_propagate(False)

        ctk.CTkLabel(
            levels_card,
            text="▦",
            font=("Arial", 50),
            text_color=ACCENT
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            levels_card,
            text="LEVELS",
            font=("Arial", 25, "bold"),
            text_color=TEXT
        ).pack()

        ctk.CTkLabel(
            levels_card,
            text="Explore five Sudoku challenges",
            font=("Arial", 14),
            text_color=MUTED
        ).pack(pady=10)

        ctk.CTkButton(
            levels_card,
            text="Explore Levels",
            width=200,
            height=40,
            corner_radius=10,
            command=self.show_levels
        ).pack(pady=15)


        # CREATE CARD

        create_card = ctk.CTkFrame(
            cards_frame,
            width=350,
            height=260,
            corner_radius=20,
            fg_color=CARD
        )

        create_card.grid(
            row=0,
            column=1,
            padx=20,
            pady=20
        )

        create_card.pack_propagate(False)

        ctk.CTkLabel(
            create_card,
            text="＋",
            font=("Arial", 50),
            text_color=USER_NUMBER_COLOR
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            create_card,
            text="CREATE YOUR OWN",
            font=("Arial", 25, "bold"),
            text_color=TEXT
        ).pack()

        ctk.CTkLabel(
            create_card,
            text="Build your own Sudoku puzzle",
            font=("Arial", 14),
            text_color=MUTED
        ).pack(pady=10)

        ctk.CTkButton(
            create_card,
            text="Create Puzzle",
            width=200,
            height=40,
            corner_radius=10,
            fg_color=USER_NUMBER_COLOR,
            hover_color="#43BBA5",
            text_color="#10141C",
            command=self.show_create_puzzle
        ).pack(pady=15)

        footer = ctk.CTkLabel(
            container,
            text="A Sudoku logic and solving experience",
            font=("Arial", 13),
            text_color=MUTED
        )

        footer.pack(side="bottom", pady=30)


    # ======================================================
    # LEVEL SCREEN
    # ======================================================

    def show_levels(self):

        self.clear_screen()

        container = self.screen

        top_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        top_frame.pack(
            fill="x",
            padx=30,
            pady=30
        )

        ctk.CTkButton(
            top_frame,
            text="← Back",
            width=100,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.show_home
        ).pack(side="left")

        ctk.CTkLabel(
            container,
            text="SELECT LEVEL",
            font=("Arial", 32, "bold"),
            text_color=TEXT
        ).pack(pady=10)

        ctk.CTkLabel(
            container,
            text="Choose your challenge",
            font=("Arial", 15),
            text_color=MUTED
        ).pack(pady=(0, 25))

        levels_container = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        levels_container.pack(
            fill="both",
            expand=True,
            padx=100
        )

        for index, level in enumerate(LEVELS):

            card = ctk.CTkFrame(
                levels_container,
                fg_color=CARD,
                corner_radius=15,
                height=90
            )

            card.pack(
                fill="x",
                pady=8
            )

            card.pack_propagate(False)

            left = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            left.pack(
                side="left",
                padx=20,
                pady=10
            )

            ctk.CTkLabel(
                left,
                text=level["name"].upper(),
                font=("Arial", 14, "bold"),
                text_color=ACCENT
            ).pack(anchor="w")

            ctk.CTkLabel(
                left,
                text=level["difficulty"],
                font=("Arial", 20, "bold"),
                text_color=TEXT
            ).pack(anchor="w")

            ctk.CTkLabel(
                left,
                text=level["description"],
                font=("Arial", 13),
                text_color=MUTED
            ).pack(anchor="w")

            ctk.CTkButton(
                card,
                text="Play →",
                width=100,
                height=35,
                command=lambda i=index: self.start_level(i)
            ).pack(
                side="right",
                padx=20
            )


    # ======================================================
    # CREATE PUZZLE SCREEN
    # ======================================================

    def show_create_puzzle(self):

        self.current_mode = "custom"
        self.current_level = None

        self.grid = [[0 for _ in range(9)] for _ in range(9)]

        self.eliminations = {}

        self.show_input_screen(
            "CREATE YOUR SUDOKU",
            "Enter the numbers of your puzzle."
        )


    # ======================================================
    # LEVEL PUZZLE GENERATION
    # ======================================================

    def start_level(self, level_index):

        level = LEVELS[level_index]

        self.current_mode = "level"
        self.current_level = level

        self.grid = self.generate_puzzle(
            level["clues"],
            level_index
        )

        self.eliminations = {}

        self.show_solving_screen(
            level["name"] + " · " + level["difficulty"]
        )


    def generate_puzzle(self, clues, level_index):

        # Start with a completed Sudoku.
        puzzle = [
            row[:] for row in SOLVED_GRID
        ]

        # Remove cells in a deterministic pattern.
        # These are demonstration presets, not professionally
        # difficulty-rated Sudoku puzzles.

        positions = []

        for row in range(9):
            for col in range(9):
                positions.append((row, col))

        # Rearrange removal order between levels.
        positions.sort(
            key=lambda cell: (
                (cell[0] * 7 + cell[1] * 3 + level_index * 5)
                % 17
            )
        )

        remove_count = 81 - clues

        for row, col in positions[:remove_count]:

            puzzle[row][col] = 0

        return puzzle


    # ======================================================
    # INPUT SCREEN
    # ======================================================

    def show_input_screen(self, title_text, subtitle_text):

        self.clear_screen()

        container = self.screen

        top_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        top_frame.pack(
            fill="x",
            padx=30,
            pady=20
        )

        ctk.CTkButton(
            top_frame,
            text="← Back",
            width=100,
            fg_color=CARD,
            command=self.show_home
        ).pack(side="left")

        ctk.CTkLabel(
            container,
            text=title_text,
            font=("Arial", 28, "bold"),
            text_color=TEXT
        ).pack(pady=10)

        ctk.CTkLabel(
            container,
            text=subtitle_text,
            font=("Arial", 14),
            text_color=MUTED
        ).pack(pady=(0, 15))

        self.build_board(
            container,
            editable=True
        )

        buttons_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        buttons_frame.pack(pady=15)

        ctk.CTkButton(
            buttons_frame,
            text="Clear Grid",
            width=130,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.clear_input_grid
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            buttons_frame,
            text="Start Solving →",
            width=160,
            command=self.start_custom_solving
        ).pack(side="left", padx=10)


    # ======================================================
    # SOLVING SCREEN
    # ======================================================

    def show_solving_screen(self, title_text="SUDOKU"):

        self.clear_screen()

        container = self.screen

        top_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        top_frame.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )

        ctk.CTkButton(
            top_frame,
            text="← Home",
            width=90,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.show_home
        ).pack(side="left")

        ctk.CTkLabel(
            top_frame,
            text=title_text,
            font=("Arial", 22, "bold"),
            text_color=TEXT
        ).pack(side="left", padx=20)

        ctk.CTkButton(
            top_frame,
            text="Reset",
            width=80,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.reset
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            top_frame,
            text="New Puzzle",
            width=100,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.show_home
        ).pack(side="right", padx=5)

        # Board

        board_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        board_frame.pack(
            pady=10
        )

        self.build_board(
            board_frame,
            editable=False
        )

        # Number buttons

        number_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        number_frame.pack(
            pady=10
        )

        for number in range(1, 10):

            ctk.CTkButton(
                number_frame,
                text=str(number),
                width=45,
                height=45,
                font=("Arial", 18),
                fg_color=CARD,
                hover_color=CARD_HOVER,
                command=lambda n=number: self.enter_number(n)
            ).pack(
                side="left",
                padx=3
            )

        # Solver buttons

        solver_buttons = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        solver_buttons.pack(
            pady=10
        )

        ctk.CTkButton(
            solver_buttons,
            text="Validate",
            width=100,
            fg_color=CARD,
            hover_color=CARD_HOVER,
            command=self.validate
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            solver_buttons,
            text="Next Move",
            width=120,
            command=self.next_move
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            solver_buttons,
            text="Solve Logically",
            width=140,
            command=self.solve_logical
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            solver_buttons,
            text="Backtracking Solving",
            width=170,
            fg_color=USER_NUMBER_COLOR,
            hover_color="#43BBA5",
            text_color="#10141C",
            command=self.solve_full
        ).pack(
            side="left",
            padx=5
        )

        # Explanation panel

        self.status_label = ctk.CTkLabel(
            container,
            text="Select a cell and enter a number, or ask for a logical move.",
            font=("Arial", 14),
            text_color=MUTED,
            wraplength=800,
            justify="center"
        )

        self.status_label.pack(
            fill="x",
            padx=20,
            pady=10
        )


    # ======================================================
    # SUDOKU BOARD
    # ======================================================

    def build_board(self, parent, editable=False):

        self.entries = []

        board = ctk.CTkFrame(
            parent,
            fg_color=GRID_COLOR,
            corner_radius=0
        )

        board.pack()

        for row in range(9):

            row_entries = []

            for col in range(9):

                cell_frame = tk.Frame(
                    board,
                    bg=GRID_COLOR
                )

                cell_frame.grid(
                    row=row,
                    column=col,
                    padx=(
                        4 if col % 3 == 0 else 1,
                        1
                    ),
                    pady=(
                        4 if row % 3 == 0 else 1,
                        1
                    )
                )

                entry = tk.Entry(
                    cell_frame,
                    width=3,
                    font=("Arial", 48),
                    justify="center",
                    bd=0,
                    relief="flat",
                    bg=CARD,
                    fg=TEXT,
                    insertbackground=TEXT
                )

                entry.pack(
                    ipadx=10,
                    ipady=10
                )

                entry.pack(
                    ipadx=5,
                    ipady=5
                )

                value = self.grid[row][col]

                if value != 0:

                    entry.insert(
                        0,
                        str(value)
                    )

                if editable:

                    entry.bind(
                        "<KeyRelease>",
                        lambda event: self.handle_input_key(event)
                    )

                    entry.bind(
                        "<FocusIn>",
                        lambda event: None
                    )

                else:

                    entry.bind(
                        "<Button-1>",
                        lambda event, r=row, c=col: self.select_cell(r, c)
                    )

                    entry.bind(
                        "<Key>",
                        lambda event, r=row, c=col: self.handle_board_key(event, r, c)
                    )

                row_entries.append(entry)

            self.entries.append(row_entries)

        if not editable:

            self.initial_grid = [
                row[:] for row in self.grid
            ]

            self.update_board_colors()


    # ======================================================
    # BOARD COLORING
    # ======================================================

    def update_board_colors(self):

        selected_row = -1
        selected_col = -1

        if self.selected_cell is not None:

            selected_row, selected_col = self.selected_cell

        for row in range(9):
            for col in range(9):

                entry = self.entries[row][col]

                original = self.initial_grid[row][col]

                selected = (
                    self.selected_cell == (row, col)
                )

                same_row = (
                    selected_row == row
                    and self.selected_cell is not None
                )

                same_col = (
                    selected_col == col
                    and self.selected_cell is not None
                )

                same_box = False

                if self.selected_cell is not None:

                    same_box = (
                        selected_row // 3 == row // 3
                        and selected_col // 3 == col // 3
                    )

                if selected:

                    background = ACCENT

                elif same_row or same_col or same_box:

                    background = HIGHLIGHT_COLOR

                else:

                    background = CARD

                if original != 0:

                    foreground = TEXT

                elif self.grid[row][col] != 0:

                    foreground = USER_NUMBER_COLOR

                else:

                    foreground = TEXT

                entry.configure(
                    bg=background,
                    fg=foreground
                )


    # ======================================================
    # CELL SELECTION
    # ======================================================

    def select_cell(self, row, col):

        self.selected_cell = (row, col)

        self.update_board_colors()


    # ======================================================
    # INPUT HANDLING
    # ======================================================

    def handle_board_key(self, event, row, col):

        self.select_cell(row, col)

        if event.char in "123456789":

            self.enter_number(
                int(event.char)
            )

            return "break"

        elif event.keysym in ("BackSpace", "Delete"):

            self.enter_number(0)

            return "break"

        return "break"


    def handle_input_key(self, event):

        entry = event.widget

        text = entry.get()

        if text and text[-1] not in "123456789":

            entry.delete(0, tk.END)

        elif len(text) > 1:

            entry.delete(0, tk.END)
            entry.insert(0, text[-1])


    def enter_number(self, number):

        if self.selected_cell is None:

            self.status_label.configure(
                text="Select a cell first."
            )

            return

        row, col = self.selected_cell

        if self.initial_grid[row][col] != 0:

            self.status_label.configure(
                text="This is a fixed cell."
            )

            return

        entry = self.entries[row][col]

        entry.delete(0, tk.END)

        if number != 0:

            entry.insert(
                0,
                str(number)
            )

        self.grid[row][col] = number

        self.update_board_colors()


    # ======================================================
    # GRID READING
    # ======================================================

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


    # ======================================================
    # DISPLAY GRID
    # ======================================================

    def display_grid(self, grid):

        for row in range(9):
            for col in range(9):

                entry = self.entries[row][col]

                entry.delete(0, tk.END)

                if grid[row][col] != 0:

                    entry.insert(
                        0,
                        str(grid[row][col])
                    )

        self.update_board_colors()


    # ======================================================
    # START CUSTOM PUZZLE
    # ======================================================

    def start_custom_solving(self):

        try:

            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

            return

        result = validate_grid(grid)

        if not result["valid"]:

            messagebox.showerror(
                "Invalid Puzzle",
                "\n".join(result["errors"])
            )

            return

        self.grid = grid

        self.eliminations = {}

        self.selected_cell = None

        self.show_solving_screen(
            "CUSTOM PUZZLE"
        )


    # ======================================================
    # CLEAR INPUT GRID
    # ======================================================

    def clear_input_grid(self):

        for row in range(9):
            for col in range(9):

                self.entries[row][col].delete(
                    0,
                    tk.END
                )

        self.grid = [
            [0 for _ in range(9)]
            for _ in range(9)
        ]


    # ======================================================
    # VALIDATION
    # ======================================================

    def validate(self):

        try:

            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

            return

        result = validate_grid(grid)

        if result["valid"]:

            self.status_label.configure(
                text="✓ Grid is valid so far."
            )

        else:

            self.status_label.configure(
                text="\n".join(result["errors"])
            )


    # ======================================================
    # NEXT LOGICAL MOVE
    # ======================================================

    def next_move(self):

        try:

            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.configure(
                text="\n".join(result["errors"])
            )

            return

        result = apply_next_logical_move(
            grid,
            self.eliminations
        )

        if result["status"] != "progress":

            self.status_label.configure(
                text=f"Status: {result['status']}"
            )

            return

        self.grid = result["grid"]

        self.eliminations = result["eliminations"]

        self.display_grid(self.grid)

        step = result["step"]

        message = (
            f"R{step['row'] + 1}C{step['col'] + 1} "
            f"= {step['number']}\n"
        )

        message += "Techniques: " + ", ".join(
            step["techniques"]
        )

        for explanation in step["explanations"]:

            message += "\n" + explanation

        self.status_label.configure(
            text=message
        )


    # ======================================================
    # LOGICAL SOLVER
    # ======================================================

    def solve_logical(self):

        try:

            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.configure(
                text="\n".join(result["errors"])
            )

            return

        result = solve_logically(grid)

        self.grid = result["grid"]

        self.eliminations = result.get(
            "eliminations",
            {}
        )

        self.display_grid(self.grid)

        self.status_label.configure(
            text=(
                f"Logical solver status: {result['status']}\n"
                f"Steps: {len(result.get('steps', []))}"
            )
        )


    # ======================================================
    # BACKTRACKING SOLVER
    # ======================================================

    def solve_full(self):

        try:

            grid = self.read_grid()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

            return

        result = validate_grid(grid)

        if not result["valid"]:

            self.status_label.configure(
                text="\n".join(result["errors"])
            )

            return

        result = solve_backtracking(grid)

        if result["status"] == "solved":

            self.grid = result["grid"]

            self.eliminations = {}

            self.display_grid(self.grid)

            self.status_label.configure(
                text="✓ Puzzle solved using backtracking."
            )

        else:

            self.status_label.configure(
                text=f"Solver status: {result['status']}"
            )


    # ======================================================
    # RESET
    # ======================================================

    def reset(self):

        if self.initial_grid is None:

            return

        self.grid = [
            row[:] for row in self.initial_grid
        ]

        self.eliminations = {}

        self.selected_cell = None

        self.display_grid(self.grid)

        self.status_label.configure(
            text="Puzzle reset."
        )


# ==========================================================
# START APPLICATION
# ==========================================================

if __name__ == "__main__":

    root = ctk.CTk()

    app = SudokuApp(root)

    root.mainloop()