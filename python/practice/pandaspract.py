# import pandas as pd
# marks = pd.Series([56,78,90,30])
# print(marks)

# import pandas as pd
# data = {'name':['ankitha','sravani','vyshu','meghana','apoorva'],'age':[22,27,23,21,22],'marks':[78,72,83,94,78]}
# df = pd.DataFrame(data)
# print(df)
# print(df.head(2))
# print(df.tail)
# print(df.shape)
# print(df.dtypes)
# print(df.info())
# print(df.describe())

#accessing specific columns 
# print(df[['name','marks']])


#single row
# print(df)
# print()
# print(df.iloc[0])
# print(df.iloc[0:2])

#accesing files using pandas
# import pandas as pd

# df1 = pd.read_csv("panda_practice_students.csv")
# print(df1.head())

# # using pandas function in data analysis
# print(df1.head(3))
# print("________________________________")
# print(df1.tail())
# print("________________________________")
# print(df1.shape)
# print("________________________________")
# print(df1.columns)
# print("________________________________")
# print(df1.info())
import pandas as pd

df1 = pd.read_csv(r"C:\your\actual\folder\pandas_practice_students.csv")
print(df1)


