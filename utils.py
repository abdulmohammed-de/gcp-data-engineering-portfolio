def calculate_bonus(salary, percentage):
    salary = int(salary)
    if salary > 0:
        bonus = salary * percentage / 100
    else:
        bonus = 0
    return bonus

def classify_salary(salary):
    if salary > 80000:
        TIER='HIGH'
    elif salary >= 50000:
        TIER='MID'
    else :
        TIER='LOW'
    return TIER

def format_employee(name, department, salary):
    employee_info=f"{name}|{department}|${salary}"
    return employee_info