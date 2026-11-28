import pandas as pd


file_name = 'F:/data/students.csv'
df = pd.read_csv(file_name)

# read
print(60 * '-')
print(df)

# shape
print(60 * '-')
print(df.shape)

# information about dataset
print(60 * '-')
df.info()

# columns
print(60 * '-')
print(df.columns.to_list())

# descriptive statistics
print(60 * '-')
print(df.describe())

# null column
print(60 * '-')
print(df.isna().sum())

# duplicate
print(60 * '-')
print(df.duplicated())













































