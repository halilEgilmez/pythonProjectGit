import sqlite3
import os

def create_database():
    if os.path.exists("students.db"):
        os.remove("students.db")

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    return conn, cursor

def create_table(cursor):
    cursor.execute('''
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            email VARCHAR UNIQUE,
            city VARCHAR
        )
    ''')

    cursor.execute('''
            CREATE TABLE courses (
                id INTEGER PRIMARY KEY,
                course_name VARCHAR NOT NULL,
                instructor TEXT,
                credits INTEGER
            )
        ''')

def insert_sample_data(cursor):
    students = [
        (1, 'Alice Johnson', 20, 'alice@gmail.com', 'New York'),    
        (2, 'Bob Smith', 19, 'bob@gmail.com', 'Chicago'),
        (3, 'Carol White', 21, 'carol@gmail.com', 'Boston'),
        (4, 'David Brown', 20, 'david@gmail.com', 'New York'),
        (5, 'Emma Davis', 22, 'emma@gmail.com', 'Seattle'),
    ]

    cursor.execute('''
        INSERT INTO courses (id, course_name, instructor, credits)
        VALUES
            (1, 'Mathematics', 'Dr. Smith', 3),
            (2, 'Physics', 'Dr. Johnson', 4),
            (3, 'Chemistry', 'Dr. Lee', 3),
            (4, 'Biology', 'Dr. Brown', 4),
            (5, 'Computer Science', 'Dr. Davis', 3)
    ''')    

    cursor.executemany('''
        INSERT INTO students (id, name, age, email, city)
        VALUES (?, ?, ?, ?, ?)
    ''', students)

    print("Sample data inserted successfully")

def basic_sql_operations(cursor):

    # Select All Records
    print("---------- Select All Records -------")
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Email: {row[3]}, City: {row[4]}")

    # Select Columns
    print("---------- Select Columns -------")
    cursor.execute("SELECT name, age FROM students")
    records = cursor.fetchall()
    print(records) 

    # 3) WHERE Clause
    print("---------- WHERE AGE = 20 -------")
    cursor.execute("SELECT * FROM students WHERE age = 20")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Email: {row[3]}, City: {row[4]}")

def main():
    conn, cursor = create_database()

    try:
        create_table(cursor)
        insert_sample_data(cursor)
        basic_sql_operations(cursor)
        conn.commit()
        print("Database and tables created successfully.")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        conn.rollback()
    finally:
        conn.close()    
    

if __name__ == "__main__":
    main()