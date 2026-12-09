from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=5.0, stretch_len=1.0)
        self.goto(position)

    def move_up(self):
        new_pos = self.ycor() + 20
        self.goto(self.xcor(), new_pos)

    def move_down(self):
        new_pos = self.ycor() - 20
        self.goto(self.xcor(), new_pos)