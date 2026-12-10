import pandas as pd

employee_data = pd.read_csv('emp.csv', encoding='utf-8')

print(employee_data)

print(employee_data[['ename','ecity']])
print(employee_data.loc[1:5][['ename','ecity']])