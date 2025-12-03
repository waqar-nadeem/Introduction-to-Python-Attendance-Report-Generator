sections = int(input("Enter number of sections: "))
students = int(input("Enter number of students in each section: "))

for i in range(sections):
    print("\nSection", i + 1)
    present = 0
    absent = 0
    for j in range(students):
        print("Student", j + 1, end=" - ")
        status = input("Enter attendance (P/A): ")
        if status.upper() == "P":
            present = present + 1
        else:
            absent = absent + 1
    print("Total Present =", present)
    print("Total Absent =", absent)
