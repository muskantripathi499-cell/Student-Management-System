print("===== STUDENT MANAGEMENT SYSTEM =====")

students = []

while True:
    name = input("\nEnter student name: ")
    marks = float(input("Enter student marks: "))

    student = {
        "name": name,
        "marks": marks
    }

    students.append(student)
    choice = input("Add another student? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\n===== ALL STUDENTS =====")

for student in students:
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("-------------------------")
    search_name = input("\nEnter student name to search: ")

    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("Student found!")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            found = True
            break

    if not found:
        print("Student not found.")


delete_name = input("\nEnter student name to delete: ")

found = False

for student in students:
    if student["name"].lower() == delete_name.lower():
        students.remove(student)
        print("Student deleted successfully!")
        deleted = True
        break

if deleted == False:
    print("Student not found!")

print("\nUpdated Student List:")
for student in students:
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("-------------------------")
