import numpy as np

# Sample student marks
marks = np.array([85, 90, 78, 92, 88, 76, 95, 89])

print("📊 Student Marks:", marks)

# Basic analysis
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Total Marks:", np.sum(marks))

# Grade system
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "D"

print("\n🎯 Grades:")
for m in marks:
    print(m, "->", get_grade(m))