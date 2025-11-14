# Programming a basic snake game

import turtle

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


# Main game loop
while True:
    wn.update()

wn.mainloop()