import csv
from utils import calculate_bonus,classify_salary,format_employee

input_file="/home/abdul/gcp_training/employees.csv"
ouput_file="/home/abdul/gcp_training/report.txt"



with open(input_file) as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            print(calculate_bonus(row['salary'],10))
            print(classify_salary(int(row['salary'])))
            print(format_employee(row['name'], row['department'], row['salary']))
        except (TypeError, ValueError) as e:
            print(f"Error:Invalid input - {e}")
        print("-" * 30)