# Employee Data Analysis by Creating ETL pipeline using Google Cloud with DataFusion and Airflow

This project focuses on building an automated, cloud-native data engineering pipeline for processing employee information. The goal is to take raw CSV files generated from various sources, clean and standardize them, and load them into a central cloud data warehouse. By leveraging Google Cloud services such as Cloud Storage, Cloud Data Fusion, BigQuery, and Airflow (Composer 3), the entire workflow is designed to run end-to-end without manual intervention. This ensures reliable data processing, high scalability, and a modern enterprise-grade architecture.

The pipeline begins with raw employee data being stored in a Google Cloud Storage bucket. Since the input CSV may contain inconsistent formatting—such as unquoted address fields with commas, empty fields, or schema mismatches—Cloud Data Fusion is used to perform structured ETL. The Data Fusion pipeline reads the CSV file, applies data cleaning and validation rules in Wrangler, and converts it into a consistent schema with fields like first_name, last_name, job_title, department, email, address, phone_number, salary, and password. After ensuring data quality, the cleaned dataset is written into a BigQuery table for further analysis.

BigQuery serves as the centralized data warehouse where the transformed and validated employee data is stored. It provides a scalable, serverless environment that enables fast SQL querying and supports downstream analytics or BI dashboards. The project uses a dedicated dataset and table within the correct GCP project to avoid access errors and ensure secure data storage. With structured data in BigQuery, organizations can easily perform reporting, build dashboards, or integrate with analytical platforms to derive meaningful insights from employee records.

To fully automate the workflow, Airflow (via Cloud Composer 3) orchestrates and schedules the Data Fusion pipeline. Airflow triggers the ETL job, monitors its execution status, retries on failure, and logs each stage of the process. This eliminates the need for manual execution and ensures the pipeline runs consistently. 

**Architecture:**

<img width="800" height="700" alt="image" src="https://github.com/user-attachments/assets/f16990c4-1082-483e-99d6-b68dda4ba1b2" />

**Looker Studio Dashboard:**

<img width="800" height="700" alt="image" src="https://github.com/user-attachments/assets/f5d14f3c-6712-496d-96b1-bc2461855ccb" />
