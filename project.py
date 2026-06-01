# Smart Campus Information System (Mini Project Integration)

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Student Registration & Grade Evaluation
students = []

def register_student():
    name = input("Enter Student Name: ")
    student_id = int(input("Enter Student ID: "))
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    # Grade Evaluation
    if marks >= 90:
        grade = "A"
        remark = "Excellent"
    elif marks >= 75:
        grade = "B"
        remark = "Very Good"
    elif marks >= 60:
        grade = "C"
        remark = "Good"
    elif marks >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"

    student = {
        "ID": student_id,
        "Name": name,
        "Age": age,
        "Marks": marks,
        "Grade": grade,
        "Remark": remark
    }

    students.append(student)

    print("\nStudent Registered Successfully!")
    print(student)

# Course Enrollment Management
def course_enrollment():
    courses = []
    max_courses = 5

    while True:
        if len(courses) >= max_courses:
            print("Maximum Course Limit Reached!")
            break

        course = input("Enter Course Name (or 'done'): ")

        if course.lower() == "done":
            break

        credits = input("Enter Credits: ")

        if not credits.isdigit():
            print("Invalid Credits! Skipping...")
            continue

        credits = int(credits)

        if credits <= 0:
            print("Credits must be positive!")
            continue

        courses.append((course, credits))

    print("\nEnrolled Courses:")
    for c, cr in courses:
        print(f"{c} - {cr} Credits")

# Display Student Records
def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(s)

# Sorting Student IDs
def sort_student_ids():
    ids = [s["ID"] for s in students]

    # Bubble Sort
    n = len(ids)

    for i in range(n):
        for j in range(0, n - i - 1):
            if ids[j] > ids[j + 1]:
                ids[j], ids[j + 1] = ids[j + 1], ids[j]

    print("Sorted Student IDs:", ids)

# Linear Search
def search_student():
    target = int(input("Enter Student ID to Search: "))

    found = False

    for s in students:
        if s["ID"] == target:
            print("Student Found:", s)
            found = True
            break

    if not found:
        print("Student Not Found")

# Fee Calculation using Functions
def calculate_fee(tuition, hostel=0, transport=0):
    return tuition + hostel + transport

def fee_module():
    tuition = float(input("Enter Tuition Fee: "))
    hostel = float(input("Enter Hostel Fee: "))
    transport = float(input("Enter Transport Fee: "))

    total = calculate_fee(tuition, hostel, transport)

    print("Total Fee =", total)

# File Handling
def save_records():
    with open("student_records.txt", "w") as file:
        file.write("ID,Name,Age,Marks,Grade\n")

        for s in students:
            file.write(f"{s['ID']},{s['Name']},{s['Age']},{s['Marks']},{s['Grade']}\n")

    print("Records Saved Successfully!")

def read_records():
    try:
        with open("student_records.txt", "r") as file:
            print("\n--- Stored Records ---")
            print(file.read())

    except FileNotFoundError:
        print("File Not Found!")

# Directory Scanning
class EmptyFolderError(Exception):
    pass

def scan_directory():
    path = input("Enter Directory Path: ")

    try:
        if not os.path.exists(path):
            raise FileNotFoundError("Invalid Directory Path")

        for root, dirs, files in os.walk(path):
            level = root.replace(path, "").count(os.sep)
            indent = " " * 4 * level

            print(f"{indent}{os.path.basename(root)}/")

            for f in files:
                print(" " * 4 * (level + 1) + f)

            if not files and not dirs:
                raise EmptyFolderError(f"Empty Folder Found: {root}")

    except FileNotFoundError as e:
        print("Error:", e)

    except EmptyFolderError as e:
        print("Custom Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)

# Performance Analysis using Pandas & NumPy
def performance_analysis():

    if not students:
        print("No Student Data Available")
        return

    df = pd.DataFrame(students)

    print("\n--- Student Data ---")
    print(df)

    scores = df["Marks"].to_numpy()

    print("\nMean Marks:", np.mean(scores))
    print("Median Marks:", np.median(scores))
    print("Standard Deviation:", np.std(scores))

    # Graph
    plt.bar(df["Name"], df["Marks"])
    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.show()

# Main Menu
while True:

    print("\n===== SMART CAMPUS INFORMATION SYSTEM =====")
    print("1. Register Student")
    print("2. Course Enrollment")
    print("3. Display Student Records")
    print("4. Sort Student IDs")
    print("5. Search Student")
    print("6. Fee Calculation")
    print("7. Save Records to File")
    print("8. Read Records from File")
    print("9. Scan Directory")
    print("10. Performance Analysis")
    print("11. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        course_enrollment()

    elif choice == "3":
        display_students()

    elif choice == "4":
        sort_student_ids()

    elif choice == "5":
        search_student()

    elif choice == "6":
        fee_module()

    elif choice == "7":
        save_records()

    elif choice == "8":
        read_records()

    elif choice == "9":
        scan_directory()

    elif choice == "10":
        performance_analysis()

    elif choice == "11":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice! Try Again.")
