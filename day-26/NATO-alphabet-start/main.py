student_dict = {
    "student": ["Angela", "James", "Lily"],
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas as pd

student_data_frame = pd.DataFrame(student_dict)

#Loop through rows of a data frame
# pandas 3.2 버전에서는 삭제 예정, itertuples() 대체
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
    pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}
data = pd.read_csv("nato_phonetic_alphabet.csv")
data_dict = {row.letter:row.code for row in data.itertuples()}
print(data_dict)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
enter_word = input("Enter a word: ").upper()
output_word = [data_dict[word] for word in enter_word]
print(output_word)

