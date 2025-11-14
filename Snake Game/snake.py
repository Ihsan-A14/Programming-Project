# Programming a basic snake game

import random
import turtle
import time

delay = 0.1

#set up a window/screen
wn = turtle.Screen()
wn.title('Snake Game')
wn.bgcolor('black')
wn.setup(width = 750, height = 750)
wn.tracer(0)

# Snake Head
head = turtle.Turtle()
head.speed(0)
head.shape('square')
head.color('green')
head.penup()
head.goto(0,0)
head.direction = 'stop' 

# Snake food
food = turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('red')
food.penup()
food.goto(0, 100)

# Snake body storing in list
segments = []

# Functions of the snake
def go_direction(d):
    if not(d == 'up' and head.direction == 'down') and not(d == 'down' and head.direction == 'up') and not(d == 'right' and head.direction == 'left') and not(d == 'left' and head.direction == 'right'):
        head.direction = d 
    return

def move(): 
    if head.direction == 'up':
        head.sety(head.ycor() + 20)

    if head.direction == 'down':
        head.sety(head.ycor() - 20)

    if head.direction == 'right':
        head.setx(head.xcor() + 20)

    if head.direction == 'left':
        head.setx(head.xcor() - 20)


def collision():
    if head.distance(food) < 20:
        food.goto(random.randint(-340, 340), random.randint(-340, 340))

        # adding a body part
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape('square')
        new_segment.color('grey') if len(segments) % 2 == 0 else new_segment.color('green')
        new_segment.penup()
        segments.append(new_segment)

    # attaching the body part of back of snake
    for index in range(len(segments) - 1, 0, -1):
        segments[index].goto(segments[index - 1].xcor(), segments[index - 1].ycor())

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())
    return

def fail_border():
    if head.xcor() > 340 or head.xcor() <  -340 or head.ycor() > 340 or head.ycor() < -340:
        time.sleep(1)
        head.goto(0,0)
        head.direction = 'stop'

        # Changing segment to first move before deleting to remove delay
        for segment in segments:
            segment.goto(1000,1000)
        segments.clear()
    return

def fail_snake():
    for segment in segments:
        if head.distance(segment) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = 'stop'

            # Changing segment to first move before deleting to remove delay
            for segment in segments:
                segment.goto(1000,1000)
            segments.clear()

    return



# Keyboard Bindings for directions
wn.listen()
wn.onkeypress(lambda: go_direction('up'), 'w')
wn.onkeypress(lambda: go_direction('down'), 's')
wn.onkeypress(lambda: go_direction('left'), 'a')
wn.onkeypress(lambda: go_direction('right'), 'd')


# Main game loop
while True:
    wn.update()

    fail_border()

    collision()

    move()

    fail_snake()

    time.sleep(delay)

wn.mainloop()