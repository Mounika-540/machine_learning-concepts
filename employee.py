import numpy as np

employees = np.array(["E1", "E2", "E3", "E4", "E5"])

old_salary = np.array([25000, 30000, 350000, 40000, 50000])

new_salary = old_salary * 1.15

print("Employee   Old Salary   New Salary")

for i in range(5):
    print(employees[i], "     ", old_salary[i], "       ", new_salary[i])