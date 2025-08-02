import pandas as pd


s1 = pd.Series([1, 2, 3, 4, 5, 6])
s2 = pd.Series({'name': 'anu', 'age': '20', 'city': 'vijayawada'})


df1 = pd.DataFrame({
    'name': ['anu', 'pujitha', 'navya', 'puni', 'sweety', 'rushi'],
    'age': [20, 19, 22, 25, 26, 19],
    'city': ['vijayawada', 'hyderabad', 'banglore', 'kerala', 'mumbai', 'delhi'],
})


df2 = pd.DataFrame({
    'name': ['anu', 'pujitha', 'navya', 'puni', 'sweety', 'rushi'],
    'math': [85, 90, 75, 88, 92, 80],
    'science': [78, 85, 82, 89, 94, 76]
})


df3 = pd.DataFrame({
    'name': ['anu', 'pujitha', 'navya', 'puni', 'sweety', 'rushi'],
    'attendance_percent': [95, 88, 92, 85, 98, 90]
})


df4 = pd.DataFrame({
    'course_id': [101, 102, 103],
    'course_name': ['Data Science', 'AI', 'Web Development'],
    'duration_months': [6, 8, 4]
})

# Additional DataFrame 4 – Enrollment Info
df5 = pd.DataFrame({
    'name': ['anu', 'pujitha', 'navya', 'puni', 'sweety', 'rushi'],
    'course_id': [101, 102, 101, 103, 102, 103]
})

print(s1)
print(s2)
print(df1)
print(df2)
print(df3)
print(df4)
print(df5)



