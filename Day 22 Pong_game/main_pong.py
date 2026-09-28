from turtle import Screen, Turtle
from raquette import Paddle

WIDTH = 800
LENGTH = 600

screen = Screen()
screen.tracer(0)

screen.setup(width = WIDTH,height = LENGTH)
screen.bgcolor("black")
screen.title("Pong")

screen.listen()
paddle_1 = Paddle(player="p1")
paddle_2 = Paddle(player="p2")

screen.onkeypress(key="Up", fun=paddle_1.move_up)
screen.onkeypress(key="Down", fun=paddle_1.move_down)

screen.onkeypress(key="z", fun=paddle_2.move_up)
screen.onkeypress(key="s", fun=paddle_2.move_down)

game_over = False
while not (game_over) :
    screen.update()

screen.exitonclick()