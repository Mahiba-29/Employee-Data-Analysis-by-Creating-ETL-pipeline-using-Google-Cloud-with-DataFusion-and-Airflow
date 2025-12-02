!pip install faker

from faker import Faker
import random
import string
import pandas as pd

num_employees = 100

fake = Faker()
employee_data = []

password_characters = string.ascii_letters + string.digits + 'm'

for _ in range(num_employees):
    employee = {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "job_title": fake.job(),
        "department": fake.company(),
        "email": fake.email(),
        "address": fake.address().replace("\n", ", "),
        "phone_number": fake.phone_number(),
        "salary": fake.random_number(digits=6),
        "password": ''.join(random.choice(password_characters) for _ in range(8))
    }

    employee_data.append(employee)

df = pd.DataFrame(employee_data)
df.to_csv("employee_data.csv", index=False)

print("CSV file 'employee_data.csv' generated successfully!")
