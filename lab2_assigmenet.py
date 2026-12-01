
import numpy as np
import pandas as pd

# Student Dataset
students = [
    {"Name": "Aman", "Course": "BCA", "Marks": 85, "Age": 20},
    {"Name": "Riya", "Course": "BBA", "Marks": 92, "Age": 21},
    {"Name": "Rahul", "Course": "BCA", "Marks": 75, "Age": 20},
    {"Name": "Priya", "Course": "BCom", "Marks": 65, "Age": 22},
    {"Name": "Neha", "Course": "BBA", "Marks": 88, "Age": 21},
    {"Name": "Karan", "Course": "BCA", "Marks": 55, "Age": 19}
]

# Business Dataset
business = [
    {"Product": "Laptop", "Category": "Electronics", "Sales": 50000, "Quantity": 5},
    {"Product": "Mobile", "Category": "Electronics", "Sales": 30000, "Quantity": 10},
    {"Product": "Chair", "Category": "Furniture", "Sales": 5000, "Quantity": 8},
    {"Product": "Table", "Category": "Furniture", "Sales": 8000, "Quantity": 4},
    {"Product": "Mouse", "Category": "Electronics", "Sales": 2000, "Quantity": 15}
]

# Convert data into DataFrames
df = pd.DataFrame(students)
bf = pd.DataFrame(business)

def student_report():
    print("\n--- Student Data ---")
    print(df.to_string(index=False))

    print("\nAverage Marks:", df["Marks"].mean())
    print("Highest Marks:", df["Marks"].max())
    print("Lowest Marks:", df["Marks"].min())

def filter_students():
    try:
        marks = float(input("Enter minimum marks: "))
        result = df[df["Marks"] >= marks]
        print("\nFiltered Students:")
        print(result.to_string(index=False))
    except ValueError:
        print("Enter a valid number!")

def sort_students():
    result = df.sort_values(by="Marks", ascending=False)
    print("\nStudents Sorted by Marks:")
    print(result.to_string(index=False))

def group_students():
    print("\nStudents Grouped by Course:")
    print(df.groupby("Course")["Marks"].mean())

def frequency_analysis():
    print("\nCourse Frequency:")
    print(df["Course"].value_counts())

    print("\nBusiness Category Frequency:")
    print(bf["Category"].value_counts())

def business_report():
    print("\n--- Business Data ---")
    print(bf.to_string(index=False))

    print("\nTotal Sales:", bf["Sales"].sum())
    print("Average Sales:", bf["Sales"].mean())

    print("\nSales by Category:")
    print(bf.groupby("Category")["Sales"].sum())

def numerical_analysis():
    marks = np.array(df["Marks"])
    sales = np.array(bf["Sales"])

    print("\n--- NumPy Analysis ---")
    print("Marks Array:", marks)
    print("Marks Sum:", np.sum(marks))
    print("Marks Mean:", np.mean(marks))
    print("Marks Maximum:", np.max(marks))
    print("Marks Minimum:", np.min(marks))

    print("\nSales Array:", sales)
    print("Total Sales:", np.sum(sales))
    print("Average Sales:", np.mean(sales))

def main():
    while True:
        print("\n===== STUDENT DATA PROCESSING SYSTEM =====")
        print("1. Display Student Report")
        print("2. Filter Students")
        print("3. Sort Students")
        print("4. Group Students by Course")
        print("5. Frequency Analysis")
        print("6. Business Report")
        print("7. NumPy Numerical Analysis")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_report()
        elif choice == "2":
            filter_students()
        elif choice == "3":
            sort_students()
        elif choice == "4":
            group_students()
        elif choice == "5":
            frequency_analysis()
        elif choice == "6":
            business_report()
        elif choice == "7":
            numerical_analysis()
        elif choice == "8":
            print("Thank you! Program ended.")
            break
        else:
            print("Invalid choice! Try again.")

main()
