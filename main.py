import turtle
import time 
import random

wn = turtle.Screen()
wn.title("Sanke Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

score = 0
high_score = 0
delay = 0.1

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

game_over_pen = turtle.Turtle()
game_over_pen.speed(0)
game_over_pen.color("yellow")
game_over_pen.penup()
game_over_pen.hideturtle()

segments = []

def update_score():
    pen.clear()
    level = (score // 5) + 1
    pen.write(
        f"score: {score} High Score: {high_score} Level: {level}", 
        align="center", 
        font=("Arial", 16, "normal")
        )
        
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

def reset_game():
    global score, delay
    
    time.sleep(2)
    
    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.goto(1000, 1000)
    
    segments.clear()

    score = 0
    speed = 0.1

    game_over_pen.clear()
    update_score()

def show_game_over():
    game_over_pen.clear()
    game_over_pen.goto(0, 0)
    game_over_pen.write(
        "GAME OVER",
        align="center",
        font=("Arial", 30, "bold")
    )
    wn.update()
    
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

update_score()

while True:
    wn.update()

    if (
        head.xcor() > 290
        or head.xcor() < -290
        or head.ycor() > 290
        or head.ycor() < -290
    ):
        show_game_over()
        reset_game()

    if head.distance(food) < 20:

        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

        score += 1

        if score > high_score:
            high_score = score

        if score % 5 == 0 and delay > 0.03: 
            delay -= 0.01
        
        update_score()

    for index in range(len(segments)-1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())
    
    move()

    for segment in segments:
        if segment.distance(head) < 20:
            show_game_over()
            reset_game()

    time.sleep(delay)