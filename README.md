# Sudoku Analysis and Solving Engine

A Python-based Sudoku application that goes beyond traditional Sudoku solving. It identifies logical deductions, analyses candidate numbers, explains solving techniques, and solves puzzles using both logical methods and backtracking.

The application features a graphical user interface built using **CustomTkinter**.

---
## 1. How to Run the Project

### Step 1: Download or clone the project

Make sure all the Python files are inside the same project directory.

### Step 2: Open the project directory

Open the folder in VS Code or navigate to it using your terminal.

### Step 3: Install the required package

```bash
pip install customtkinter
```
this program uses a third-party library called customtinker. so make sure to install it before running the program 

## 2. Features

- Interactive 9 × 9 Sudoku grid.
- Create and enter your own Sudoku puzzles.
- Five predefined Sudoku difficulty levels.
- Sudoku grid validation.
- Candidate number calculation for empty cells.
- Logical solving techniques:
  - Naked Singles
  - Hidden Singles
  - Naked Pairs
- Step-by-step logical deductions.
- Explanations for detected solving techniques.
- Automatic logical solving.
- Backtracking-based solving.
- Modern graphical interface using CustomTkinter.

---

## 3. Requirements

Before running the project, make sure you have:

- Python 3.8 or newer.
- pip (Python package installer).
- CustomTkinter.

### Installing CustomTkinter

**CustomTkinter is not a built-in Python library.** It is an external Python package that must be installed separately.

Open your terminal (Command Prompt, PowerShell, or VS Code terminal) and execute:

```bash
pip install customtkinter
```

Wait for the installation to complete.



### Step 4: Run the application

Execute:

```bash
python main.py
```

The Sudoku application should now open.

---

## 4. Project Structure

The project is divided into multiple Python files. Each file handles a specific part of the Sudoku engine.

```text
Sudoku-Analysis-Engine/
│
├── main.py
│
├── candidate_engine.py
├── validation_engine.py
├── techniques.py
├── deduction_manager.py
├── logical_solver.py
├── backtracking.py
│
└── README.md
```

### Description of Each File

| File | Responsibility |
|---|---|
| `main.py` | Creates the graphical interface and connects the GUI with the solving engine. |
| `candidate_engine.py` | Calculates possible candidate numbers for empty Sudoku cells. |
| `validation_engine.py` | Checks whether the Sudoku grid follows Sudoku rules and whether it is solved. |
| `techniques.py` | Contains logical deduction techniques such as Naked Singles, Hidden Singles, and Naked Pairs. |
| `deduction_manager.py` | Collects deductions from different techniques, handles duplicates and conflicts, and ranks deductions. |
| `logical_solver.py` | Applies logical deductions and manages the logical solving process. |
| `backtracking.py` | Solves Sudoku puzzles using the backtracking algorithm. |

---

## 5. How the Sudoku Engine Works

The application uses two different approaches to solve Sudoku puzzles:

1. Logical Solving
2. Backtracking

### A. Candidate Calculation

The candidate engine determines which numbers can legally fit into an empty cell.

For every empty cell, it checks:

- Numbers already present in the same row.
- Numbers already present in the same column.
- Numbers already present in the same 3 × 3 box.

Numbers that are already used in these areas are eliminated.

The remaining numbers are called **candidates**.

For example:

If an empty cell can contain only 2, 5, or 8, its candidate list is:

```text
{2, 5, 8}
```

The candidate engine provides this information to the logical deduction system.

### B. Logical Deduction

The logical solver attempts to solve the puzzle using Sudoku techniques rather than guessing numbers.

The current implementation includes:

**1. Naked Single**

When an empty cell has only one possible candidate, that number must occupy the cell.

**2. Hidden Single**

When a particular number can appear in only one empty cell within a row, column, or 3 × 3 box, that number must occupy that cell.

**3. Naked Pair**

When two cells in the same row, column, or box contain exactly the same two candidates, those candidates can be eliminated from the other cells in that unit.

The deduction manager collects the results from these techniques and organizes them.

The logical solver then processes the deductions, updates candidate eliminations, and applies placements.

### C. Backtracking

If logical techniques cannot solve a puzzle, the backtracking algorithm provides another solving approach.

Backtracking works by:

1. Finding an empty cell.
2. Calculating its possible candidates.
3. Trying one candidate.
4. Continuing recursively with the updated grid.
5. If a contradiction is reached, undoing the previous choice and trying another candidate.
6. Repeating until a valid solution is found or all possibilities are exhausted.

The implementation also uses the **Minimum Remaining Values (MRV)** strategy.

Instead of choosing an arbitrary empty cell, it selects the cell with the fewest possible candidates. This helps reduce unnecessary exploration.

---

## 6. How the GUI Works

The graphical interface is developed using CustomTkinter.

CustomTkinter provides the visual components, while the Sudoku engine handles the actual calculations.

The GUI communicates with the backend modules through Python function calls.

The application provides:

- Puzzle selection.
- Custom puzzle creation.
- Interactive Sudoku grid.
- Number input.
- Grid validation.
- Logical solving controls.
- Backtracking solving.

The GUI and solving logic are kept separate so that the solving engine can be modified without completely rewriting the interface.

---

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Underlying GUI functionality |
| Lists and Dictionaries | Sudoku grid and deduction data structures |
| Sets | Candidate calculation and elimination |
| Recursion | Backtracking algorithm |

---
