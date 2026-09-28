from turtle import Turtle

PLAYER_1_X = 350
PLAYER_2_X = -350

WIDTH = 5
LENGTH = 1

UP = 270
DOWN = 90

class Paddle(Turtle):

    def __init__(self,color:str='white', player:str="p1", speed:int = 0) :
        super().__init__()
        self.color = color
        self.player = player
        self.y_pos = 0
        self.x_pos = 0
        self.speed = speed
        self.width = WIDTH
        self.length = LENGTH
        self.player_choice()
        self.paddle = self.create_paddle()
        self.paddle.speed(speed)



    def player_choice(self):
        if self.player == "p1":
            self.x_pos = PLAYER_1_X
        elif self.player == "p2":
            self.x_pos = PLAYER_2_X

    def create_paddle(self):
        paddle = Turtle(shape = "square")
        paddle.penup()
        paddle.color(self.color)
        paddle.resizemode(rmode = "user")
        paddle.shapesize(stretch_len = self.length, stretch_wid=self.width )
        paddle.setposition(x = self.x_pos, y = self.y_pos)

        return paddle

    def move_up(self):
        if self.y_pos < 300:
            self.paddle.penup()
            self.y_pos = self.paddle.ycor() + 20
            self.paddle.sety( self.y_pos)
        elif self.y_pos == 300 :
            self.paddle.penup()
            self.y_pos = 280
            self.paddle.sety( self.y_pos)


    def move_down(self):
        if self.y_pos > -300:
            self.paddle.penup()
            self.y_pos  = self.paddle.ycor() - 20
            self.paddle.sety( self.y_pos)
        elif self.y_pos == -300 :
            self.paddle.penup()
            self.y_pos = -280
            self.paddle.sety( self.y_pos)