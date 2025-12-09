import tkinter as tk
from tkinter import messagebox
import random

class SimpleSudoku:
    def __init__(self, root):
        self.root = root
        root.title("Судоку 9x9")

        self.entries = [[None]*9 for _ in range(9)]
        self.difficulty = tk.StringVar(value="Лёгкий")
        self.live_check = tk.BooleanVar(value=False)

        self.build_grid()
        self.build_buttons()
        self.new_game()

    def build_grid(self):
        frame = tk.Frame(self.root)
        frame.pack()
        for r in range(9):
            for c in range(9):
                cell_frame = tk.Frame(
                    frame,
                    highlightbackground="black",
                    highlightcolor="black",
                    highlightthickness=1
                )
                padx = 2 if c % 3 else 6
                pady = 2 if r % 3 else 6
                cell_frame.grid(row=r, column=c, padx=padx, pady=pady)

                e = tk.Entry(cell_frame, width=4, font=("Arial",28), justify="center")
                e.pack(ipadx=10, ipady=10)
                e.bind("<KeyRelease>", self.on_change)  
                self.entries[r][c] = e

    def build_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(frame, text="Проверить", command=self.check).pack(side="left", padx=5)
        tk.Button(frame, text="Решение", command=self.show_solution).pack(side="left", padx=5)
        tk.Button(frame, text="Новая игра", command=self.new_game).pack(side="left", padx=5)

        tk.OptionMenu(frame, self.difficulty, "Лёгкий", "Средний", "Сложный").pack(side="left", padx=5)
        tk.Checkbutton(frame, text="Проверять по ходу решения", variable=self.live_check).pack(side="left", padx=5)

    def generate_solution(self):
        def is_valid(board, r, c, n):
            for i in range(9):
                if board[r][i] == n or board[i][c] == n:
                    return False
            br, bc = r//3*3, c//3*3
            for i in range(3):
                for j in range(3):
                    if board[br+i][bc+j] == n:
                        return False
            return True

        def fill(board):
            for r in range(9):
                for c in range(9):
                    if board[r][c] == 0:
                        nums = list(range(1,10))
                        random.shuffle(nums)
                        for n in nums:
                            if is_valid(board, r, c, n):
                                board[r][c] = n
                                if fill(board):
                                    return True
                                board[r][c] = 0
                        return False
            return True

        board = [[0]*9 for _ in range(9)]
        fill(board)
        return board

    def new_game(self):
        # генерируем новое решение
        self.solution = self.generate_solution()

        # количество подсказок по уровню сложности
        level = self.difficulty.get()
        clues = 40 if level == "Лёгкий" else 20 if level == "Средний" else 17

        # очистка поля и фона
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                e.config(state="normal", disabledforeground="black")
                e.delete(0, tk.END)
                e.config(bg="white")

        # случайные подсказки
        cells = [(r,c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        keep = set(cells[:clues])

        for r in range(9):
            for c in range(9):
                if (r,c) in keep:
                    self.entries[r][c].insert(0, str(self.solution[r][c]))
                    self.entries[r][c].config(state="disabled", disabledforeground="black")
                else:
                    self.entries[r][c].config(state="normal")

    def on_change(self, event):
        # очистка подсветки при вводе
        widget = event.widget
        widget.config(bg="white")
        #проверка
        val = widget.get()
        if val and (not val.isdigit() or val == "0" or len(val) > 1):
            widget.delete(0, tk.END)
            return
        if self.live_check.get():
            self.live_validate()

    def live_validate(self):
        # простая подсветк: красный — неверно, желтый — пусто
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                val = e.get()
                if not val:
                    e.config(bg="#f5e56d")  
                elif val.isdigit():
                    e.config(bg="white" if int(val) == self.solution[r][c] else "#ff0000")

    def check(self):
        errors = 0
        empty = False
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                val = e.get()
                if val == "":
                    empty = True
                    e.config(bg="#fff8c2")
                elif not val.isdigit() or int(val) != self.solution[r][c]:
                    errors += 1
                    e.config(bg="#ffc9c9")
                else:
                    e.config(bg="white")

        if empty:
            messagebox.showinfo("Проверка", "Не все клетки заполнены.")
            return
        if errors:
            messagebox.showinfo("Проверка", f"Есть ошибки: {errors}. Проверьте выделенные клетки.")
            return
        messagebox.showinfo("Проверка", "Поздравляю! Всё верно.")

    def show_solution(self):
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                e.config(state="normal")
                e.delete(0, tk.END)
                e.insert(0, str(self.solution[r][c]))
                e.config(state="disabled", disabledforeground="green", bg="white")

if __name__ == "__main__":
    root = tk.Tk()
    SimpleSudoku(root)
    root.mainloop()
