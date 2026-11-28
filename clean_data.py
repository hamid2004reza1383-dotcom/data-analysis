# import essential libraries
import pandas as pd


# ETL
# ==================== extract ====================
file_name = 'F:/data/students.csv'
df = pd.read_csv(file_name)

print(f"number of rows before drop duplicate : {len(df)}")



# ==================== transform ====================
# drop duplicate
print(60 * '-')
df = df.drop_duplicates()
print('number of rows after drop duplicate : {0}'.format(len(df)))


# fill NaN
print(60 * '-')
score_columns = ['math' , 'science' , 'english']
for col in score_columns:
    mean_value = df[col].mean()
    df[col] = df[col].fillna(mean_value)
    df[col] = df[col].round(1)
print(df.isna().sum())


# creating new column named average
print(60 * '-')
df['average'] = df[score_columns].mean(axis = 1).round(2)


def get_grade(ave):
    if ave >= 85:
        return 'A'
    elif ave >= 70:
        return 'B'
    elif ave >= 55:
        return 'C'
    else:
        return 'D'

# creating new column named grade
df['grade'] = df['average'].apply(get_grade)


# ==================== load ====================
df.to_csv('F:/data/student_clean.csv' , index = False)














































