import random
import pandas as pd

# numbers = [1, 2, 3]
# new_list = []
# for i in numbers:
#     new_list.append(i + 1)
# print(new_list)

# List Comprehension
# new_list = [n + 1 for n in numbers]
# print(new_list)

# names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
# long_names = [name.upper() for name in names if len(name) > 5]
# print(long_names)
# students_scores = {student:random.randint(1, 100) for student in names}
# print(students_scores)
# passed_students = {student:score for student, score in students_scores.items() if score > 60}
# print(passed_students)

student_dict = {
    "student": ["Alex", "Beth", "Caroline"],
    "score": [56, 76, 98]
}

df = pd.DataFrame(student_dict)
# print(df)

for (index, row) in df.iterrows():
    print(row.student, row.score)

for row in df.itertuples():
    print(row.student, row.score)

# print(df["student"])
# print(df["score"])