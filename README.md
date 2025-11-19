# ETL_PROJECT - Student Marks Processing

## Project Overview
This project demonstrates a simple **ETL (Extract, Transform, Load)** pipeline using Python.  
It extracts student marks from a CSV file, cleans the data, and uploads it into a MySQL database.  


## Files in the Project
- `etl_student.py` → Python script performing the ETL operations (cleaning and database insertion).  
- `student_marks.csv` → Sample dataset containing student names and marks.  


## ETL Steps

1. **Extract**
   - Read data from `student_marks.csv` using **Pandas**.  

2. **Transform**
   - Handle missing values by replacing them with `0`.  
   - Clean data to ensure consistency and correctness.  

3. **Load**
   - Connect to **MySQL** database.  
   - Insert cleaned data into the `student_marks` table.  


## Technologies Used
- **Python** (pandas, mysql.connector)  
- **MySQL** (Database for storing student marks)  
- **VS Code** (Development environment)  


## How to Run the Project
1. Make sure Python and MySQL are installed.  
2. Update the database connection details in `etl_student.py`.  
3. Run the Python script:
   ```bash
   python etl_student.py


# FIle structure
ETL_PROJECT/
   ├── .gitignore
   ├── etl_student.py
   ├── README.md
   └── student_marks.csv


# Author
Renu Joshi
