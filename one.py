import pandas as pd

# Load the Excel file
df = pd.read_csv("bangla_stopwords.csv")

# Specify the column name you want to extract
column_name = "word_list"

# Convert the column to a list (dropping NaN if needed)
values_list = df[column_name].dropna().tolist()

print(len(values_list))
