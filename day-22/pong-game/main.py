from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(fun = r_paddle.move_up, key="Up")
screen.onkey(fun = r_paddle.move_down, key="Down")
screen.onkey(fun = l_paddle.move_up, key="w")
screen.onkey(fun = l_paddle.move_down, key="s")

def game_tick():
    ball.move()
    # 공이 벽에 부딪친다.
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # 패들에 공이 부딪친다.
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    # 오른쪽으로 공이 나가다. 왼쪽 득점
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    # 왼쪽으로 공이 나가다. 오른쪽 득점
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()

    screen.ontimer(game_tick, ball.move_speed)
    screen.update()

screen.ontimer(game_tick, ball.move_speed)
screen.exitonclick()

