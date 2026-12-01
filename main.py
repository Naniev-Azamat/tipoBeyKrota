import random
import tkinter as tk

WIDTH = 500
HEIGHT = 500
SIZE = 45

window = tk.Tk()
window.title("Бей зеленый, не бей красный")
window.resizable(False, False)

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

score = 0
game_over = False
current_square = None
current_color = None
timer_id = None

score_text = canvas.create_text(
    15, 15, anchor="nw", fill="white", font=("Arial", 14, "bold"), text=f"Очки: {score}"
)

def update_score(new_score):
    global score
    score = new_score
    canvas.itemconfig(score_text, text=f"Очки: {score}")

def end_game():
    global game_over, timer_id
    game_over = True
    if timer_id is not None:
        window.after_cancel(timer_id)
    canvas.delete("square")
    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 - 20,
        fill="#ff5555",
        font=("Arial", 24, "bold"),
        text="ПРОИГРЫШ!",
    )
    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 20,
        fill="white",
        font=("Arial", 13),
        text=f"Итого очков: {score}. Нажми R для рестарта",
    )

def spawn_square():
    global current_square, current_color, timer_id
    if game_over:
        return

    canvas.delete("square")

    if random.random() < 0.65:
        current_color = "green"
        fill_color = "#2ecc71"
    else:
        current_color = "red"
        fill_color = "#e74c3c"

    x = random.randint(20, WIDTH - SIZE - 20)
    y = random.randint(55, HEIGHT - SIZE - 20)

    current_square = canvas.create_rectangle(
        x, y, x + SIZE, y + SIZE, fill=fill_color, tags="square"
    )

    timer_id = window.after(1000, spawn_square)

def on_click(event):
    global timer_id
    if game_over or current_square is None:
        return

    clicked = canvas.find_overlapping(event.x, event.y, event.x, event.y)
    if current_square not in clicked:
        return

    if current_color == "green":
        update_score(score + 1)
        canvas.delete("square")
        if timer_id is not None:
            window.after_cancel(timer_id)
        spawn_square()
    elif current_color == "red":
        end_game()

def restart_game(event):
    global score, game_over, timer_id, score_text
    if not game_over:
        return
    if timer_id is not None:
        window.after_cancel(timer_id)
    canvas.delete("all")
    score = 0
    game_over = False
    score_text = canvas.create_text(
        15, 15, anchor="nw", fill="white", font=("Arial", 14, "bold"), text="Очки: 0"
    )
    spawn_square()

canvas.bind("<Button-1>", on_click)
window.bind("<r>", restart_game)
window.bind("<R>", restart_game)

spawn_square()
window.mainloop()

spawn_square()
window.mainloop()