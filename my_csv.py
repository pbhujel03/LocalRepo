# import numpy as np
import pandas as pd

#load the csv
df = pd.read_csv('data.csv')

# #show the whole csv
# print(df)

# #get all names
# print(df['name'])

# #get first row
# print(df.iloc[0])

#PREVIEWING THE DATASET
# print(df.head()) #shows first 5 rows
# print(df.head(1)) #shows first row

# print(df.tail()) # shows the bottom few rows
# print(df.tail(1)) # shows the last row

#UNDERSTANDING THE STRUCTURE
# print(df.info())

#STATISTICAL SUMMARY
print(df.describe())

#DESCRIBE NON NUMERICAL DATA TOO
# print(df.describe(include="all"))

# print(df.columns)
# print(df.shape)
# print(df.dtypes)