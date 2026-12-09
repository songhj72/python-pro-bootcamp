# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperature = []
#     for row in data:
#         if row[1] != "temp":
#             temperature.append(int(row[1]))
#     print(temperature)

import pandas as pd

# data = pd.read_csv("weather_data.csv")
# print(type(data))
# print(data["temp"])

# data_dict = data.to_dict()
# print(data_dict)
# temp_list = data["temp"].to_list()

# print(round(sum(temp_list) / len(temp_list), 1))
# print(data["temp"].mean())
# print(data["temp"].max())

# # 컬럼 데이타 가져오기
# print(data["condition"])
# print(data.condition)

# # 행 데이타 가져오기
# print(data[data.day == "Monday"])
# print(data[data.temp == data.temp.max()])

# monday = data[data.day == "Monday"]
# monday_temp = monday.temp
# print(monday_temp * 9/5 + 32)

# # dataframe 만들기
# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "score": [76, 56, 65]
# }
# new_data = pd.DataFrame(data_dict)
# data.to_csv("new_data.csv")

data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

# 방법1
# gray_squirrels_count  = len(data[data["Primary Fur Color"] == "Gray"])
# red_squirrels_count   = len(data[data["Primary Fur Color"] == "Cinnamon"])
# black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])
# print(gray_squirrels_count)
# print(red_squirrels_count)
# print(black_squirrels_count)
#
# data_dic = {
#     "Fur Color": ["Gray", "Cinnamon", "Black"],
#     "Count": [gray_squirrels_count, red_squirrels_count, black_squirrels_count]
# }
#
# df = pd.DataFrame(data_dic)
# df.to_csv("squirrel_count.csv")

# 방법2
df = pd.DataFrame = data["Primary Fur Color"].value_counts(dropna=False).reset_index()
df.columns = ["Fur Color", "Count"]
df.to_csv("squirrel_count.csv")

