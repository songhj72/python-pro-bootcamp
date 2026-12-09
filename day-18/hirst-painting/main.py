import turtle as t
import random

# import colorgram
#
# color_list = []
# colors = colorgram.extract("images.jpg", 10)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     color_list.append((r,g,b))
# print(color_list)

reo = t.Turtle()

color_list = [(249, 243, 246), (116, 180, 211), (240, 150, 53), (23, 107, 164), (167, 49, 67), (42, 49, 116)]
t.colormode(255)

reo.hideturtle()
reo.penup()
reo.speed("fastest")
reo.penup()
reo.teleport(-300, -200)

for j in range(1, 11):
    for i in range(10):
        color = random.choice(color_list)
        reo.dot(20, color)
        reo.forward(50)
    reo.teleport(-300, -200 + (50 * j))

screen = t.Screen()
screen.exitonclick()
