import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

file_name = 'F:/data/student_clean.csv'
df = pd.read_csv(file_name)

# ==================== visualization by seaborn ====================
sns.set_theme(style = 'whitegrid')


# histogram
fig , ax = plt.subplots(figsize = (7,4))
sns.histplot(data=df , x='average'  , color = "#2a6fdb" , ax = ax)
ax.set(
    title = 'distribution of student average',
    xlabel = 'average',
    ylabel = 'number of student'
)
# fig.savefig('F:/sns_hist.png')
# plt.close(fig)


# bar plot
fig , ax = plt.subplots(figsize = (6,4))
sns.barplot(
    data = df,
    x = 'class_name',
    y = 'average',
    order = ['10A' , '10B' , '10C'],
    errorbar = None,
    color = "#3aa17e",
    ax = ax
)
ax.set(
    title = 'average score by class',
    xlabel = 'class',
    ylabel = 'average',
    ylim = (0 , 100)
)
# fig.savefig('F:/sns_bar.png')
# plt.close(fig)


# scatter plot
fig , ax = plt.subplots(figsize = (6 , 4.5))
sns.scatterplot(
    data = df,
    x = 'study_hours',
    y = 'average',
    color = "#e08a1e",
    ax = ax
)
ax.set(
    title = 'study hors vs average',
    xlabel = 'study hours per day',
    ylabel = 'average'
)
# fig.savefig('F:/sns.scatter.png')
# plt.close(fig)
plt.show()






























































