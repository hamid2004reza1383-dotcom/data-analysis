import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('F:/data/student_clean.csv')


# ==================== visualization by matplotlib ====================
# histogram
plt.figure(figsize = (7,4))
plt.hist(data['average'] , bins = 8 , color = "#2a6fdb" , histtype = 'stepfilled')
plt.title('distribution of students average')
plt.xlabel('average')
plt.ylabel('number student')
# plt.savefig('F:/data/histogram_1.png')
# plt.close()


# bar plot
class_ave = data.groupby('class_name')['average'].mean()
plt.figure(figsize = [6,4])
plt.bar(class_ave.index , class_ave.values)
plt.title('average score by class')
plt.xlabel('class')
plt.ylabel('average')
plt.ylim(0 , 100)
# plt.savefig('F:/data/class_average.png')
# plt.close()


# scatter plot
plt.figure(figsize = (6 , 4.5))
plt.scatter(data['study_hours'] , data['average'])
plt.title('study hours vs average')
plt.xlabel('study hours per day')
plt.ylabel('average')
# plt.savefig('F:/data/study_vs_average.png')
# plt.close()


#bar plot
grade_count = data['grade'].value_counts().sort_index()
plt.figure(figsize = (4,6))
plt.bar(grade_count.index , grade_count.values)
plt.title('number of student per grade')
plt.xlabel('grade')
plt.ylabel('student')
# plt.savefig('F:/data/grade.png')
# plt.close()
plt.show()












































