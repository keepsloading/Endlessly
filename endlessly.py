import tkinter as tk


WIDTH = 800
HEIGHT = 300
GROUND_Y = 240

PLAYER_X = 80
PLAYER_WIDTH = 30
PLAYER_HEIGHT = 40

GRAVITY = 1.2
JUMP_VELOCITY = -16


class EndlesslyGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Endlessly")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white", highlightthickness=0)
        self.canvas.pack()

        self.root.bind("<space>", self.jump)
        self.root.bind("<KeyPress-r>", self.restart)
        self.root.bind("<KeyPress-R>", self.restart)

        self.player = None
        self.ground = None
        self.score_text = None
        self.message_text = None

        self.obstacles = []
        self.player_y = 0
        self.player_velocity = 0
        self.on_ground = True
        self.score = 0
        self.game_over = False
        self.frame_count = 0
        self.spawn_timer = 0
        self.base_speed = 6

        self.start_game()

    def start_game(self):
        self.canvas.delete("all")
        self.obstacles.clear()

        self.player_y = GROUND_Y - PLAYER_HEIGHT
        self.player_velocity = 0
        self.on_ground = True
        self.score = 0
        self.game_over = False
        self.frame_count = 0
        self.spawn_timer = 0
        self.base_speed = 6

        self.ground = self.canvas.create_line(0, GROUND_Y, WIDTH, GROUND_Y, width=2)
        self.player = self.canvas.create_rectangle(
            PLAYER_X,
            self.player_y,
            PLAYER_X + PLAYER_WIDTH,
            self.player_y + PLAYER_HEIGHT,
            fill="black",
        )
        self.score_text = self.canvas.create_text(70, 30, text="Score: 0", font=("Arial", 14), fill="black")
        self.message_text = None

        self.update_game()

    def jump(self, event=None):
        if not self.game_over and self.on_ground:
            self.player_velocity = JUMP_VELOCITY
            self.on_ground = False

    def restart(self, event=None):
        if self.game_over:
            self.start_game()

    def create_obstacle(self):
        height = 25 + (self.frame_count % 25)
        width = 20 + (self.frame_count % 10)
        x1 = WIDTH
        y1 = GROUND_Y - height
        x2 = WIDTH + width
        y2 = GROUND_Y
        obstacle = self.canvas.create_rectangle(x1, y1, x2, y2, fill="tomato", outline="tomato")
        self.obstacles.append(obstacle)

    def update_player(self):
        self.player_velocity += GRAVITY
        self.player_y += self.player_velocity

        if self.player_y >= GROUND_Y - PLAYER_HEIGHT:
            self.player_y = GROUND_Y - PLAYER_HEIGHT
            self.player_velocity = 0
            self.on_ground = True

        self.canvas.coords(
            self.player,
            PLAYER_X,
            self.player_y,
            PLAYER_X + PLAYER_WIDTH,
            self.player_y + PLAYER_HEIGHT,
        )

    def move_obstacles(self):
        speed = self.base_speed + self.score / 200
        remaining = []

        for obstacle in self.obstacles:
            self.canvas.move(obstacle, -speed, 0)
            x1, y1, x2, y2 = self.canvas.coords(obstacle)
            if x2 >= 0:
                remaining.append(obstacle)
            else:
                self.canvas.delete(obstacle)

        self.obstacles = remaining

    def check_collision(self):
        px1, py1, px2, py2 = self.canvas.coords(self.player)

        for obstacle in self.obstacles:
            ox1, oy1, ox2, oy2 = self.canvas.coords(obstacle)
            overlap_x = px1 < ox2 and px2 > ox1
            overlap_y = py1 < oy2 and py2 > oy1
            if overlap_x and overlap_y:
                return True

        return False

    def end_game(self):
        self.game_over = True
        self.message_text = self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2 - 15,
            text=f"Game Over\nFinal Score: {int(self.score)}\nPress R to restart",
            font=("Arial", 18),
            fill="black",
            justify="center",
        )

    def update_game(self):
        if self.game_over:
            return

        self.frame_count += 1
        self.score += 1
        self.spawn_timer += 1

        self.update_player()

        spawn_gap = max(45, 90 - int(self.score / 40))
        if self.spawn_timer >= spawn_gap:
            self.create_obstacle()
            self.spawn_timer = 0

        self.move_obstacles()

        if self.check_collision():
            self.end_game()
            return

        self.canvas.itemconfig(self.score_text, text=f"Score: {int(self.score)}")
        self.root.after(16, self.update_game)


if __name__ == "__main__":
    root = tk.Tk()
    game = EndlesslyGame(root)
    root.mainloop()
