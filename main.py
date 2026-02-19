from database import connect, create_table

create_table()

def seed_students():
    conn = connect()
    cursor = conn.cursor()

    students = [
        ("Ali Rahmonov", 20, "A"),
        ("Zarina Karimova", 19, "B"),
        ("Muhammad Yusuf", 21, "A"),
        ("Madina Sharipova", 22, "C"),
        ("Said Olimov", 18, "B")
    ]

    cursor.executemany(
        "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
        students
    )

    conn.commit()
    conn.close()
    print("Sample students added!")

def show_students():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n--- Student List ---")
    for student in students:
        print(f"ID: {student[0]} | Name: {student[1]} | Age: {student[2]} | Grade: {student[3]}")

    conn.close()

while True:
    print("\n1. Add Sample Students")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        seed_students()
    elif choice == "2":
        show_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
