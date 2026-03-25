import tkinter as tk

# ---------------- DDA LINE ALGORITHM ----------------
def draw_dda(canvas, x1, y1, x2, y2, color="black"):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps):
        canvas.create_rectangle(x, y, x+1, y+1, outline=color)
        x += x_inc
        y += y_inc


# ---------------- DRAW SHIP ----------------
def draw_ship(canvas, x_offset):
    base_y = 280

    # Ship hull (Top wider, bottom narrower)
    canvas.create_polygon(
        80 + x_offset, base_y - 50,    # top left
        420 + x_offset, base_y - 50,   # top right
        380 + x_offset, base_y,        # bottom right
        120 + x_offset, base_y,        # bottom left
        fill="brown", outline="black"
    )

    # Front extension
    canvas.create_polygon(
        420 + x_offset, base_y - 50,
        450 + x_offset, base_y - 25,
        380 + x_offset, base_y,
        fill="brown", outline="black"
    )

    # Cabin
    canvas.create_rectangle(
        200 + x_offset, base_y - 130,
        330 + x_offset, base_y - 50,
        fill="lightgray", outline="black"
    )

    # Windows
    canvas.create_rectangle(220 + x_offset, base_y - 110,
                            250 + x_offset, base_y - 90,
                            fill="skyblue", outline="black")

    canvas.create_rectangle(270 + x_offset, base_y - 110,
                            300 + x_offset, base_y - 90,
                            fill="skyblue", outline="black")

    # Mast (using DDA)
    draw_dda(canvas, 360 + x_offset, base_y - 50,
             360 + x_offset, base_y - 160, "black")

    # Flag
    canvas.create_polygon(
        360 + x_offset, base_y - 160,
        400 + x_offset, base_y - 140,
        360 + x_offset, base_y - 120,
        fill="red", outline="black"
    )


# ---------------- ANIMATION ----------------
def animate():
    global x_pos

    canvas.delete("all")

    # Sky (white)
    canvas.create_rectangle(0, 0, 800, 280,
                            fill="white", outline="white")

    # Ocean (blue)
    canvas.create_rectangle(0, 280, 800, 400,
                            fill="blue", outline="blue")

    # Ship
    draw_ship(canvas, x_pos)

    # Translation
    x_pos += 3
    if x_pos > 800:
        x_pos = -500

    root.after(50, animate)


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("2D Ship Animation using DDA and Translation")

canvas = tk.Canvas(root, width=800, height=400)
canvas.pack()

x_pos = 0

animate()
root.mainloop()
