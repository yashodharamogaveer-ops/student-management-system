import mysql.connector

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="student_db"
)

cursor = db.cursor()

# Validation Functions

def valid_name(name):
    return name.replace(" ", "").isalpha()

def valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def valid_marks(marks):
    return marks.isdigit() and 0 <= int(marks) <= 100

def valid_semester(sem):
    return sem.isdigit() and 1 <= int(sem) <= 8


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    # ADD STUDENT
    if choice == "1":

        reg_no = input("Registration Number: ")

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=%s",
            (reg_no,)
        )

        if cursor.fetchone():
            print("Registration Number already exists!")
            continue

        name = input("Student Name: ")

        while not valid_name(name):
            print("Only letters allowed!")
            name = input("Student Name: ")

        course = input("Course: ")

        semester = input("Semester (1-8): ")

        while not valid_semester(semester):
            print("Enter semester between 1 and 8")
            semester = input("Semester: ")

        phone = input("Phone Number: ")

        while not valid_phone(phone):
            print("Enter valid 10-digit phone number")
            phone = input("Phone Number: ")

        marks = input("Marks (0-100): ")

        while not valid_marks(marks):
            print("Marks must be between 0 and 100")
            marks = input("Marks: ")

        sql = """
        INSERT INTO students
        (reg_no, name, course, semester, phone, marks)
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (
            reg_no,
            name,
            course,
            semester,
            phone,
            marks
        )

        cursor.execute(sql, values)
        db.commit()

        print("Student Added Successfully")

    # VIEW STUDENTS
    elif choice == "2":

        cursor.execute("SELECT * FROM students")
        data = cursor.fetchall()

        if len(data) == 0:
            print("No Records Found")
        else:

            print("-" * 90)
            print(
                f"{'Reg No':<12}"
                f"{'Name':<20}"
                f"{'Course':<15}"
                f"{'Sem':<8}"
                f"{'Phone':<15}"
                f"{'Marks':<10}"
            )
            print("-" * 90)

            for row in data:
                print(
                    f"{row[0]:<12}"
                    f"{row[1]:<20}"
                    f"{row[2]:<15}"
                    f"{row[3]:<8}"
                    f"{row[4]:<15}"
                    f"{row[5]:<10}"
                )

    # SEARCH STUDENT
    elif choice == "3":

        reg_no = input("Enter Registration Number: ")

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=%s",
            (reg_no,)
        )

        student = cursor.fetchone()

        if student:
            print("\nStudent Found")
            print("Reg No :", student[0])
            print("Name   :", student[1])
            print("Course :", student[2])
            print("Semester :", student[3])
            print("Phone :", student[4])
            print("Marks :", student[5])
        else:
            print("Student Not Found")

    # UPDATE STUDENT
    elif choice == "4":

        reg_no = input("Enter Registration Number: ")

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=%s",
            (reg_no,)
        )

        if not cursor.fetchone():
            print("Student Not Found")
            continue

        name = input("New Name: ")

        while not valid_name(name):
            print("Only letters allowed!")
            name = input("New Name: ")

        course = input("New Course: ")

        semester = input("New Semester: ")

        while not valid_semester(semester):
            print("Enter semester between 1 and 8")
            semester = input("Semester: ")

        phone = input("New Phone Number: ")

        while not valid_phone(phone):
            print("Enter valid 10-digit phone number")
            phone = input("Phone Number: ")

        marks = input("New Marks: ")

        while not valid_marks(marks):
            print("Marks must be between 0 and 100")
            marks = input("Marks: ")

        sql = """
        UPDATE students
        SET name=%s,
            course=%s,
            semester=%s,
            phone=%s,
            marks=%s
        WHERE reg_no=%s
        """

        cursor.execute(
            sql,
            (name, course, semester, phone, marks, reg_no)
        )

        db.commit()

        print("Record Updated Successfully")

    # DELETE STUDENT
    elif choice == "5":

        reg_no = input("Enter Registration Number: ")

        cursor.execute(
            "SELECT * FROM students WHERE reg_no=%s",
            (reg_no,)
        )

        if cursor.fetchone():

            cursor.execute(
                "DELETE FROM students WHERE reg_no=%s",
                (reg_no,)
            )

            db.commit()

            print("Student Deleted Successfully")

        else:
            print("Student Not Found")

    # EXIT
    elif choice == "6":

        print("Thank You")
        break

    else:
        print("Invalid Choice")

db.close()