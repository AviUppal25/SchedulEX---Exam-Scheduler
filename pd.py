import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Emily', 'Frank', 'Grace', 'Henry', 'Ivy', 'Jack'],
        'Age': [25, 30, 35, 22, 28, 40, 32, 45, 27, 33],
        'City': ['New York', 'San Francisco', 'Los Angeles', 'Chicago', 'Boston', 'Seattle', 'Denver', 'Austin', 'Miami', 'Phoenix'],
        'Salary': [60000, 70000, 80000, 55000, 65000, 90000, 75000, 100000, 62000, 80000]}
df = pd.DataFrame(data)

print(df.head())

# print(df['Name'])

# print(df[['Name', 'Age','Salary']])

df['Salary'] = [50000, 60000, 70000]

# Remove a column
# df = df.drop(columns=['City'])

# # Modify values
# df['Age'] = df['Age'] + 1