# FileNotFoundError
# with open("a_file.txt", "r") as file:
#     file.read()
import json

# KeyError
# a_dic = {"key": "value"}
# value = a_dic["non_exist_key"]

# IndexError
# a_list = ['a', 'b', 'c']
# a = a_list[3]

# TypeError
# text = "abc"
# print(text + 5)

# try:
#     file = open("a_file.txt")
#     a_dic = {"key": "value"}
#     print(a_dic["key"])
# except FileNotFoundError:
#     file = open("a_file.txt", "w")
#     file.write("something")
# except KeyError as error_message:
#     print(f"The key {error_message} does not exist.")
# else:
#     content = file.read()
#     print(content)
# finally:
#     raise TypeError("This is an error that I made up.")

height = float(input("Height: "))
weight = int(input("Weight: "))

if height > 3:
    raise ValueError("인간의 키가 3m보다 클 수 없습니다.")

bmi = weight / (height ** 2)
print(bmi)
