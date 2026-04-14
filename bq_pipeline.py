import csv
from google.cloud import bigquery
from utils import calculate_bonus,classify_salary,format_employee

input_file="/home/abdul/gcp_training/employees.csv"
project_id = "project-ea62db6e-69df-4c21-8d4"
dataset_id = "my_first_dataset"
table_id = "employees_transformed_v2"

client=bigquery.Client(project=project_id)
table_ref=f"{dataset_id}.{table_id}"

job_config=bigquery.LoadJobConfig(
    schema =
            [
                bigquery.SchemaField("name","STRING"),
                bigquery.SchemaField("department","STRING"),
                bigquery.SchemaField("salary","FLOAT"),
                bigquery.SchemaField("salary_tier","STRING"),
                bigquery.SchemaField("bonus","FLOAT")
            ],
    write_disposition="WRITE_TRUNCATE",
)


rows_to_insert=[]

with open(input_file) as f:
    reader=csv.DictReader(f)
    for row in reader:
        try:
            salary=int(row['salary'])
            transformed_row= {
                "name":row['name'],
                "department":row['department'],
                "salary":salary,
                "salary_tier":classify_salary(salary),
                "bonus":calculate_bonus(salary,10)
            }
            rows_to_insert.append(transformed_row)
        except (TypeError, ValueError) as e:
            print(f"Skipping invalid row: {row['name']}-{e}")


print(f"Total rows to load: {len(rows_to_insert)}")


load_job=client.load_table_from_json(
    rows_to_insert,
    table_ref,
    job_config=job_config
)

load_job.result()

print(f"Successfully loaded {len(rows_to_insert)} rows into {table_ref}")