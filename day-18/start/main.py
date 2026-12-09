import turtle as t
import random

# 1.별칭 사용
reo = t.Turtle()

# reo.shape("turtle")
# reo.color("coral")

# for i in range(4):
#     reo.forward(100)
#     reo.right(90)

# 2.점선 그리기
# for _ in range(15):
#     reo.forward(10)
#     reo.penup()
#     reo.forward(10)
#     reo.pendown()

# 3.도형 그리기
# def draw_tutle(loop):
#     i = 360 / loop
#     for _ in range(loop):
#         reo.forward(100)
#         reo.right(i)
# t_color = ["red", "green", "blue", "yellow", "orange", "purple", "pink", "brown",
#            "gray", "black", "lightblue", "gold"]
# for j in range(3, 12):
#     reo.color(random.choice(t_color))
#     draw_tutle(j)

# 4.무작위 행보, 임의의 색상
# t.colormode(255)
#
# def random_color():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     return r, g, b
#
# head = [0, 90, 180, 270]
# reo.pensize(10)
# reo.speed("fastest")
#
# for _ in range(200):
#     reo.color(random_color())
#     reo.forward(30)
#     reo.setheading(random.choice(head))

# 5. 스피로그래프 그리기
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

t.colormode(255)
reo.speed("fastest")

def draw_circle(gab):
    for i in range(int(360 / gab)):
        reo.color(random_color())
        reo.circle(100)
        reo.setheading(reo.heading() + gab)

draw_circle(5)

screen = t.Screen()
screen.exitonclick()

