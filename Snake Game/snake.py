# Programming a basic snake game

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

# Functions of the snake
def go_direction(d):
    head.direction = d


def move(): 
    if head.direction == 'up':
        head.sety(head.ycor() + 20)

    if head.direction == 'down':
        head.sety(head.ycor() - 20)

    if head.direction == 'right':
        head.setx(head.xcor() + 20)

    if head.direction == 'left':
        head.setx(head.xcor() - 20)

# Keyboard Bindings for directions
wn.listen()
wn.onkeypress(lambda: go_direction('up'), 'w')
wn.onkeypress(lambda: go_direction('down'), 's')
wn.onkeypress(lambda: go_direction('left'), 'a')
wn.onkeypress(lambda: go_direction('right'), 'd')


# Main game loop
while True:
    wn.update()

    move()

    time.sleep(delay)

wn.mainloop()