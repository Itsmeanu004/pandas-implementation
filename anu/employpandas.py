import pandas as pd

data = {
    'department': ['IT', 'HR', 'IT', 'HR'],
    'salary': [50000, 60000, 70000, 67000]
}

df = pd.DataFrame(data)

print(df.groupby('department')['salary'].mean())
