import json
import os

DATA_FILE = "attendance_data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"students": {}}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def add_student(data, roll_no, name, course):
    if roll_no in data["students"]:
        print("Student already exists.")
        return
    data["students"][roll_no] = {
        "name": name,
        "course": course,
        "total_classes": 0,
        "present_classes": 0,
    }
    save_data(data)
    print("Student added.")


def mark_attendance(data, roll_no, status):
    student = data["students"].get(roll_no)
    if not student:
        print("Student not found.")
        return
    s = status.strip().upper()
    if s not in ("P", "A"):
        print("Enter P or A.")
        return
    student["total_classes"] += 1
    if s == "P":
        student["present_classes"] += 1
    save_data(data)
    print("Attendance marked.")


def display_attendance(data):
    if not data["students"]:
        print("No students.")
        return
    for roll_no, info in data["students"].items():
        total = info["total_classes"]
        pct = (info["present_classes"] / total * 100) if total > 0 else 0.0
        print(f"{roll_no} | {info['name']} | {info['course']} | {info['present_classes']}/{total} | {pct:.2f}%")


def main():
    data = load_data()
    while True:
        print("1. Add Student  2. Mark Attendance (P/A)  3. Display  4. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_student(data, input("Roll No: ").strip(), input("Name: ").strip(), input("Course: ").strip())
        elif choice == "2":
            mark_attendance(data, input("Roll No: ").strip(), input("P or A: ").strip())
        elif choice == "3":
            display_attendance(data)
        elif choice == "4":
            break


if __name__ == "__main__":
    main()