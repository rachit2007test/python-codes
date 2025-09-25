import random
import sys
import tkinter as tk

# --- Game Config ---
GRID_SIZE = 20        # pixels per grid cell
GRID_W = 30           # grid columns
GRID_H = 20           # grid rows
TICK_MS = 120         # game speed (lower = faster)
BG_COLOR = "#111317"
SNAKE_COLOR = "#6ee7b7"
HEAD_COLOR = "#34d399"
FOOD_COLOR = "#FF0084"
TEXT_COLOR = "#e5e7eb"

# Directions as (dx, dy) grid steps
DIRS = {
    "Left": (-1, 0),
    "Right": (1, 0),
    "Up": (0, -1),
    "Down": (0, 1),
}
OPPOSITE = {"Left": "Right", "Right": "Left", "Up": "Down", "Down": "Up"}

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake — Tkinter Edition")
        self.root.resizable(False, False)

        # Canvas & UI
        px_w, px_h = GRID_W * GRID_SIZE, GRID_H * GRID_SIZE
        self.canvas = tk.Canvas(root, width=px_w, height=px_h, bg=BG_COLOR, highlightthickness=0)
        self.canvas.grid(row=0, column=0, columnspan=3)

        self.score_var = tk.StringVar(value="Score: 0")
        self.high_var = tk.StringVar(value="High: 0")
        self.status_var = tk.StringVar(value="Press Enter to start")

        tk.Label(root, textvariable=self.score_var, fg=TEXT_COLOR, bg=BG_COLOR, font=("Consolas", 12)).grid(row=1, column=0, sticky="w")
        tk.Label(root, textvariable=self.status_var, fg=TEXT_COLOR, bg=BG_COLOR, font=("Consolas", 12)).grid(row=1, column=1)
        tk.Label(root, textvariable=self.high_var, fg=TEXT_COLOR, bg=BG_COLOR, font=("Consolas", 12)).grid(row=1, column=2, sticky="e")

        # Keyboard
        root.bind("<Key>", self.on_key)

        # Game state
        self.running = False
        self.paused = False
        self.after_id = None
        self.high_score = 0

        self.reset()

    # --- Game control ---
    def reset(self):
        self.canvas.delete("all")
        # Draw grid border
        self.canvas.create_rectangle(2, 2, GRID_W*GRID_SIZE-2, GRID_H*GRID_SIZE-2, outline="#22262e")

        start_x = GRID_W // 3
        start_y = GRID_H // 2
        self.snake = [(start_x, start_y), (start_x-1, start_y), (start_x-2, start_y)]
        self.direction = "Right"
        self.pending_dir = "Right"
        self.score = 0
        self.food = None
        self.spawn_food()
        self.draw_all()
        self.update_labels()

    def start(self):
        if not self.running:
            self.running = True
            self.paused = False
            self.status_var.set("Use arrow keys | P: Pause | R: Restart | Esc: Quit")
            self.tick()

    def pause(self):
        if not self.running:
            return
        self.paused = not self.paused
        if self.paused:
            self.status_var.set("Paused (P to resume)")
            if self.after_id:
                self.root.after_cancel(self.after_id)
                self.after_id = None
        else:
            self.status_var.set("Use arrow keys | P: Pause | R: Restart | Esc: Quit")
            self.tick()

    def game_over(self):
        self.running = False
        self.status_var.set("Game Over — Press R to restart")
        self.high_score = max(self.high_score, self.score)
        self.update_labels()
        # Flash effect
        for _ in range(2):
            self.canvas.configure(bg="#220c12")
            self.canvas.update()
            self.root.after(80)
            self.canvas.configure(bg=BG_COLOR)
            self.canvas.update()
            self.root.after(80)

    # --- Input ---
    def on_key(self, event):
        key = event.keysym
        if key in DIRS:
            # prevent 180° turn
            if OPPOSITE.get(key) != self.direction:
                self.pending_dir = key
            if not self.running:
                self.start()
        elif key in ("Return", "KP_Enter"):
            self.start()
        elif key in ("p", "P"):
            self.pause()
        elif key in ("r", "R"):
            self.reset()
            self.start()
        elif key == "Escape":
            self.root.quit()

    # --- Game loop ---
    def tick(self):
        if not self.running or self.paused:
            return

        # Apply buffered direction (so quick reversals are safe)
        if OPPOSITE.get(self.pending_dir) != self.direction:
            self.direction = self.pending_dir

        dx, dy = DIRS[self.direction]
        head_x, head_y = self.snake[0]
        new_head = (head_x + dx, head_y + dy)

        # Collisions: walls
        if not (0 <= new_head[0] < GRID_W and 0 <= new_head[1] < GRID_H):
            self.game_over()
            return

        # Collisions: self
        if new_head in self.snake:
            self.game_over()
            return

        # Move snake
        self.snake.insert(0, new_head)

        # Eat food?
        if new_head == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()  # remove tail

        self.draw_all()
        self.update_labels()

        self.after_id = self.root.after(self.speed_for_score(), self.tick)

    def speed_for_score(self):
        # Slightly speed up as score increases, down to a reasonable floor
        return max(60, int(TICK_MS * (0.94 ** self.score)))

    # --- Rendering ---
    def draw_all(self):
        self.canvas.delete("seg")
        self.canvas.delete("food")

        # Draw food
        self.draw_cell(self.food, FOOD_COLOR, tag="food")

        # Draw snake segments
        for i, cell in enumerate(self.snake):
            color = HEAD_COLOR if i == 0 else SNAKE_COLOR
            self.draw_cell(cell, color, tag="seg")

    def draw_cell(self, cell, color, tag=None):
        if not cell:
            return
        x, y = cell
        x1 = x * GRID_SIZE
        y1 = y * GRID_SIZE
        x2 = x1 + GRID_SIZE
        y2 = y1 + GRID_SIZE
        pad = 2
        self.canvas.create_rectangle(
            x1 + pad, y1 + pad, x2 - pad, y2 - pad,
            fill=color, outline="", tags=tag
        )

    def update_labels(self):
        self.score_var.set(f"Score: {self.score}")
        self.high_var.set(f"High: {self.high_score}")

    # --- Food logic ---
    def spawn_food(self):
        free = {(x, y) for x in range(GRID_W) for y in range(GRID_H)} - set(self.snake)
        if not free:
            # Player filled the board—win!
            self.food = None
            self.status_var.set("You win! Press R to play again")
            self.running = False
            return
        self.food = random.choice(tuple(free))


def main():
    # On some Linux environments, tkinter may be missing; fail gracefully.
    try:
        root = tk.Tk()
    except tk.TclError as e:
        print("This game requires Tkinter (usually included with Python).")
        print("Error:", e)
        sys.exit(1)

    # Nice dark window background behind labels
    root.configure(bg=BG_COLOR)
    game = SnakeGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
