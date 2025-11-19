# ETL process on the student_marks project

import pandas as pd          # For handling CSV files and dataframes
import mysql.connector       # For connecting and interacting with MySQL

# Extract - Load the CSV file

df = pd.read_csv("student_marks.csv")  # Read CSV file into a pandas DataFrame
print("CSV file loaded successfully")
print(df.head())                      # Optional: Display first few rows to check the data

#Transform - Clean the data

# Replace missing values (NaN) with 0 for numeric columns

df['Math'] = df['Math'].fillna(0)
df['Science'] = df['Science'].fillna(0)
df['Python'] = df['Python'].fillna(0)

print("Missing values filled with 0")
print(df.head())                          # Check data after cleaning

# Load :Connect to MySQL and insert data

# Connect to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",                            
    database="etl_demo"                    
)
cursor = connection.cursor()               # Create a cursor object to execute SQL queries

# Define SQL query with placeholders (%s) to prevent SQL injection

sql = """INSERT INTO students (Student_Id, Name, Math, Science, Python)
         VALUES (%s, %s, %s, %s, %s)"""

# Insert data row by row

for _, row in df.iterrows():                      # Loop through each row in the DataFrame
    data = (row['Student_Id'], row['Name'], row['Math'], row['Science'], row['Python'])
    cursor.execute(sql, data)                      

# Commit all changes to the database
connection.commit()
print("Data loaded into MySQL successfully")

# Close the cursor and connection
cursor.close()
connection.close()
