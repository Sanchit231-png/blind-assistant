import tkinter as tk
from tkinter import filedialog
import time
import threading

CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
DELAY = 0.3  # Delay in seconds between generations

class GameOfLife:
    def __init__(self, master):
        self.master = master
        self.master.title("Conway's Game of Life")
        self.running = False
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.theme = "light"

        self.canvas = tk.Canvas(master, width=CELL_SIZE*GRID_WIDTH, height=CELL_SIZE*GRID_HEIGHT, bg="white")
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.toggle_cell)

        self.btn_frame = tk.Frame(master)
        self.btn_frame.pack()

        tk.Button(self.btn_frame, text="Start", command=self.start).grid(row=0, column=0)
        tk.Button(self.btn_frame, text="Pause", command=self.pause).grid(row=0, column=1)
        tk.Button(self.btn_frame, text="Clear", command=self.clear).grid(row=0, column=2)
        tk.Button(self.btn_frame, text="Export", command=self.export_grid).grid(row=0, column=3)
        tk.Button(self.btn_frame, text="Import", command=self.import_grid).grid(row=0, column=4)
        tk.Button(self.btn_frame, text="Toggle Theme", command=self.toggle_theme).grid(row=0, column=5)

        self.speed_scale = tk.Scale(self.btn_frame, from_=0.05, to=1, resolution=0.05, label="Speed (s)", orient=tk.HORIZONTAL)
        self.speed_scale.set(DELAY)
        self.speed_scale.grid(row=1, columnspan=6, sticky="we")

        self.draw_grid()

    def toggle_cell(self, event):
        row = event.y // CELL_SIZE
        col = event.x // CELL_SIZE
        self.grid[row][col] ^= 1
        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                x0 = c * CELL_SIZE
                y0 = r * CELL_SIZE
                x1 = x0 + CELL_SIZE
                y1 = y0 + CELL_SIZE
                fill = "black" if self.grid[r][c] else "white"
                if self.theme == "dark":
                    fill = "white" if self.grid[r][c] else "black"
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=fill, outline="gray")

    def start(self):
        if not self.running:
            self.running = True
            threading.Thread(target=self.run).start()

    def pause(self):
        self.running = False

    def run(self):
        while self.running:
            self.next_generation()
            self.draw_grid()
            time.sleep(self.speed_scale.get())

    def next_generation(self):
        new_grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                live_neighbors = self.count_neighbors(r, c)
                if self.grid[r][c] == 1 and live_neighbors in (2, 3):
                    new_grid[r][c] = 1
                elif self.grid[r][c] == 0 and live_neighbors == 3:
                    new_grid[r][c] = 1
        self.grid = new_grid

    def count_neighbors(self, r, c):
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        count = 0
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < GRID_HEIGHT and 0 <= nc < GRID_WIDTH:
                count += self.grid[nr][nc]
        return count

    def clear(self):
        self.running = False
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.draw_grid()

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.canvas.config(bg="black" if self.theme == "dark" else "white")
        self.draw_grid()

    def export_grid(self):
        filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if filename:
            with open(filename, 'w') as f:
                for row in self.grid:
                    f.write("".join(str(cell) for cell in row) + "\n")

    def import_grid(self):
        filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if filename:
            with open(filename, 'r') as f:
                lines = f.readlines()
                for r, line in enumerate(lines):
                    for c, val in enumerate(line.strip()):
                        if r < GRID_HEIGHT and c < GRID_WIDTH:
                            self.grid[r][c] = int(val)
            self.draw_grid()

if __name__ == "__main__":
    root = tk.Tk()
    game = GameOfLife(root)
    root.mainloop()
    