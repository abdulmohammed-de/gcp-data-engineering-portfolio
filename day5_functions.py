def calculate_bonus(salary, percentage):
    try:
        if salary > 0:
            bonus = salary * percentage/100
        else:
            bonus = 0
        return bonus
    except TypeError as e:
        print(f"Error:Invaliad input - {e}")
        return 0

def classify_salary(salary):
    if salary > 80000:
        TIER='HIGH'
    elif salary >= 50000:
        TIER='MID'
    else :
        TIER='LOW'
    return TIER

def format_employee(name, department, salary):
    employee_info=f"{name}|{department}|${salary:,}"
    return employee_info


print(calculate_bonus("kuch", 10))
print(classify_salary(92000))
print(classify_salary(65000))
print(classify_salary(40000))
print(format_employee("John Smith", "Engineering", 95000))