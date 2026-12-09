from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="레이싱 베팅", prompt="어느 거북이가 이길거 같아? 색상을 입력하세요: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
all_turtles = []

if user_bet:
    is_race_on = True

for i in range(0, 6):
    reo = Turtle(shape="turtle")
    reo.color(colors[i])
    reo.penup()
    reo.goto(x=-230, y=-100 + (i * 40))
    all_turtles.append(reo)

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winner = turtle.pencolor()
            if winner == user_bet:
                print(f"이겼어요! {winner} 거북이가 이겼어요!")
            else:
                print(f"졌어요! {winner} 거북이가 이겼어요!")

        random_number = random.randint(0, 10)
        turtle.forward(random_number)


screen.exitonclick()

