import turtle
import random

score = 0
game_over = False


screen = turtle.Screen()
screen.bgcolor("lightgreen")
screen.title("Catch The Turtle")
FONT = ("Courier", 20, "normal")

score_turtle = turtle.Turtle()
countdown_turtle = turtle.Turtle()
target_turtle = turtle.Turtle()

#score turtle
def setup_score_turtle():
    score_turtle.hideturtle()
    score_turtle.color("darkblue")
    score_turtle.penup()

    top_height = screen.window_height() /2
    y = top_height * 0.8

    score_turtle.setpos(0,y)
    score_turtle.write(arg="Score: 0",move=False, align="center", font=FONT)

def setup_countdown_turtle():
    countdown_turtle.hideturtle()
    countdown_turtle.color("red")
    countdown_turtle.penup()

    top_height = screen.window_height() /2
    y = top_height * 0.9
    countdown_turtle.setpos(0,y)

def make_turtle():
    target_turtle.penup()
    target_turtle.shape("turtle")
    target_turtle.shapesize(2,2)
    target_turtle.color("brown")
    target_turtle.speed("fastest")
    target_turtle.onclick(handle_click)

def handle_click(x,y):
    global score
    if not game_over:
        score += 1
        score_turtle.clear()
        score_turtle.write(f"Score: {score}", move=False, align="center", font=FONT)

def move_turtle_randomly():
    if not game_over:
        max_y = screen.window_height() /2
        max_x = screen.window_width() /2
        rand_x = random.randint(int(-max_x), int(max_x))
        rand_y = random.randint(int(-max_y), int(max_y))
        target_turtle.setpos(rand_x,rand_y)
        screen.ontimer(move_turtle_randomly,1000)

def count_down(time_left):
    global game_over
    countdown_turtle.clear()

    if time_left > 0:
        countdown_turtle.write(str(time_left), move=False, align="center", font=FONT)
        screen.ontimer(lambda: count_down(time_left - 1),1000)
    else:
        game_over = True
        countdown_turtle.write(str(game_over), move=False, align="center", font=FONT)
        target_turtle.hideturtle()


setup_score_turtle()
setup_countdown_turtle()
make_turtle()
move_turtle_randomly()
count_down(15)

turtle.mainloop()
