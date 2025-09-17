import tkinter as tk
import random

# Game settings
WIDTH = 500
HEIGHT = 400
SEG_SIZE = 20
INITIAL_SPEED = 150  # milliseconds
IN_GAME = True

# Directions
UP = 'Up'
DOWN = 'Down'
LEFT = 'Left'
RIGHT = 'Right'

class SnakeGame(tk.Canvas):
    def __init__(self):
        super().__init__(width=WIDTH, height=HEIGHT, background='black', highlightthickness=0)
        self.snake_positions = [(100, 100), (80, 100), (60, 100)]
        self.food_position = self.set_new_food()
        self.direction = RIGHT
        self.score = 0
        self.high_score = 0
        self.speed = INITIAL_SPEED

        self.create_objects()
        self.bind_all("<Key>", self.on_key_press)

        self.after(self.speed, self.perform_actions)

        # Restart button
        self.restart_btn = tk.Button(self.master, text="Restart", command=self.restart_game, font=('Arial', 12))
        self.restart_btn.pack(pady=10)

    def create_objects(self):
        self.delete("all")
        # Draw snake with alternating colors
        colors = ['green', 'lime', 'darkgreen']
        for idx, (x, y) in enumerate(self.snake_positions):
            color = colors[idx % len(colors)]
            self.create_rectangle(x, y, x+SEG_SIZE, y+SEG_SIZE, fill=color, tag="snake")
        # Draw food
        fx, fy = self.food_position
        self.create_oval(fx, fy, fx+SEG_SIZE, fy+SEG_SIZE, fill='red', tag="food")
        # Draw score and high score
        self.create_text(50, 12, text=f"Score: {self.score}", fill='white', font=('Arial', 12), tag="score")
        self.create_text(150, 12, text=f"High Score: {self.high_score}", fill='yellow', font=('Arial', 12), tag="high_score")

    def set_new_food(self):
        while True:
            x = random.randint(0, (WIDTH-SEG_SIZE)//SEG_SIZE) * SEG_SIZE
            y = random.randint(0, (HEIGHT-SEG_SIZE)//SEG_SIZE) * SEG_SIZE
            if (x, y) not in self.snake_positions:
                return (x, y)

    def on_key_press(self, e):
        new_direction = e.keysym
        opposites = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}
        if new_direction in [UP, DOWN, LEFT, RIGHT] and new_direction != opposites[self.direction]:
            self.direction = new_direction

    def perform_actions(self):
        global IN_GAME
        if IN_GAME:
            self.move_snake()
            self.check_collisions()
            self.check_food_collision()
            self.create_objects()
            self.after(self.speed, self.perform_actions)
        else:
            self.create_text(WIDTH//2, HEIGHT//2, text="GAME OVER", fill='red', font=('Arial', 24))
            self.create_text(WIDTH//2, HEIGHT//2+30, text="Press Restart to play again", fill='white', font=('Arial', 14))

    def move_snake(self):
        x, y = self.snake_positions[0]
        if self.direction == UP:
            y -= SEG_SIZE
        elif self.direction == DOWN:
            y += SEG_SIZE
        elif self.direction == LEFT:
            x -= SEG_SIZE
        elif self.direction == RIGHT:
            x += SEG_SIZE
        new_head = (x, y)
        self.snake_positions = [new_head] + self.snake_positions[:-1]

    def check_collisions(self):
        global IN_GAME
        x, y = self.snake_positions[0]
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT or (x, y) in self.snake_positions[1:]:
            IN_GAME = False
            if self.score > self.high_score:
                self.high_score = self.score

    def check_food_collision(self):
        if self.snake_positions[0] == self.food_position:
            self.snake_positions.append(self.snake_positions[-1])
            self.score += 1
            # Increase speed slightly as score increases
            if self.speed > 50:
                self.speed -= 3
            self.food_position = self.set_new_food()

    def restart_game(self):
        global IN_GAME
        IN_GAME = True
        self.snake_positions = [(100, 100), (80, 100), (60, 100)]
        self.food_position = self.set_new_food()
        self.direction = RIGHT
        self.score = 0
        self.speed = INITIAL_SPEED
        self.create_objects()
        self.after(self.speed, self.perform_actions)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Snake Game")
    game = SnakeGame()
    game.pack()
    root.mainloop()
