# ================================
# Student Record Management System
# ================================

import sqlite3  # Import SQLite library (used for database)


# ---------------------------
# Step 1: Connect to Database
# ---------------------------
# If 'students.db' does not exist, it will be created automatically
conn = sqlite3.connect("students.db")

# Create a cursor object to execute SQL commands
cursor = conn.cursor()


# ---------------------------------
# Step 2: Create Table (if not exist)
# ---------------------------------
cursor.execute(
    """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
"""
)
conn.commit()  # Save changes


# ---------------------------
# Step 3: Functions
# ---------------------------


# Function to add new student record
def add_student(id, name, age, course):
    cursor.execute(
        "INSERT INTO students (id, name, age, course) VALUES (?, ?, ?, ?)",
        (id, name, age, course),
    )
    conn.commit()
    print("✅ Student added successfully!")


# Function to display all students
def display_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()  # Fetch all records
    if rows:
        print("\n📋 Student Records:")
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")
    else:
        print("\n⚠ No records found!")


# Function to search student by ID
def search_student(student_id):
    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    row = cursor.fetchone()
    if row:
        print(
            f"\n🔎 Found Student -> ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}"
        )
    else:
        print("\n⚠ Student not found!")


# Function to update student details
def update_student(student_id, name, age, course):
    cursor.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, student_id),
    )
    conn.commit()
    print("✅ Student record updated successfully!")


# Function to delete student
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    print("🗑 Student record deleted successfully!")


# ---------------------------
# Step 4: Menu Driven Program
# ---------------------------

while True:
    print("\n====== Student Record Management System ======")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        add_student(id, name, age, course)

    elif choice == "2":
        display_students()

    elif choice == "3":
        id = int(input("Enter Student ID to search: "))
        search_student(id)

    elif choice == "4":
        id = int(input("Enter Student ID to update: "))
        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        course = input("Enter New Course: ")
        update_student(id, name, age, course)

    elif choice == "5":
        id = int(input("Enter Student ID to delete: "))
        delete_student(id)

    elif choice == "6":
        print("👋 Exiting... Goodbye!")
        break

    else:
        print("⚠ Invalid Choice! Please try again.")

# Close the database connection at the end
conn.close()
