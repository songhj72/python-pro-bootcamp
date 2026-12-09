import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("US State Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pd.read_csv("50_states.csv")
all_states = data["state"].to_list()
guess_states = []

while len(guess_states) < 50:
    answer_state = screen.textinput(title=f"{len(guess_states)}/50 States Correct",
                                    prompt="What's another state's name?").title()
    if answer_state == "Exit":
        # missing_states = []
        # for state in all_states:
        #     if state not in guess_states:
        #         missing_states.append(state)
        missing_states = [state for state in all_states if state not in guess_states]
        pd.DataFrame(missing_states).to_csv("states_to_learn.csv")
        break
    if answer_state in all_states:
        t = turtle.Turtle()
        t.hideturtle()
        t.color("black")
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(int(state_data.iloc[0].x), int(state_data.iloc[0].y))
        t.write(answer_state)
        guess_states.append(answer_state)




# 화면 마우스 클릭한 x, y 값 가져오기
# def get_mouse_click_pos(x, y):
#     print(x, y)
#
# turtle.onscreenclick(get_mouse_click_pos)
# turtle.mainloop()