import pandas as pd

# load data
df = pd.read_csv('F:/data/student_clean.csv')

# performing statistical analyses
# average of each lesson
print(60 * '-')
print(df[['math' , 'science' , 'english']].mean().round(2))


# best student
print(60 * '-')
top_10 = df.sort_values('average' , ascending = False).head(10)
print(top_10[['name' , 'average' , 'grade']])


# best class
print(60 * '-')
print(df.groupby('class_name')['average'].mean().round(2))


# boy and girl
print(60 * '-')
print(df.groupby('gender')['average'].mean().round(2))


# absences
print(60 * '-')
many_absences = df[df['absences'] > 4]
print(many_absences[['name' , 'absences' , 'average']])


# correlation between study_hours and average
print(60 * '-')
corr_study = df['average'].corr(df['study_hours'])
print(f"correlation : {round(corr_study , 2)}")


# correlation between absences and average
print(60 * '-')
corr_absences = df['average'].corr(df['absences'])
print(f"correlation between average and absences : {round(corr_absences , 2)}")










































