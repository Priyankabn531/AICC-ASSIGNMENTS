# Storytelling with Graphs

import matplotlib.pyplot as plt

# Sample dataset: Student marks
subjects = ["Math", "Science", "English", "History", "Computer"]
marks = [85, 90, 75, 70, 95]

# Bar Chart
plt.figure()
plt.bar(subjects, marks)
plt.title("Bar Chart - Student Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# Pie Chart
plt.figure()
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Pie Chart - Marks Distribution")
plt.show()

# Histogram
plt.figure()
plt.hist(marks, bins=5)
plt.title("Histogram - Marks Frequency")
plt.xlabel("Marks Range")
plt.ylabel("Frequency")
plt.show()
