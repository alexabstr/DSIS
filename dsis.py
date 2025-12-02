# ============================================
# DIGITAL STUDENT INFORMATION MANAGER (DSIM)
# CC104 – Data Structures and Algorithms
# ============================================

from collections import deque

students = []          # List of student dictionaries
activity_log = deque() # Queue for logs (FIFO)


# -------------------------------
# Algorithm: BUBBLE SORT (by name)
# -------------------------------
def bubble_sort_by_name(student_list):
    n = len(student_list)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if student_list[j]["name"].lower() > student_list[j + 1]["name"].lower():
                student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]
    return student_list


# -------------------------------
# Algorithm: QUICK SORT (by grade)
# -------------------------------
def quick_sort_by_grade(student_list):
    if len(student_list) <= 1:
        return student_list
    pivot = student_list[0]["grade"]
    left = [x for x in student_list[1:] if x["grade"] < pivot]
    right = [x for x in student_list[1:] if x["grade"] >= pivot]
    return quick_sort_by_grade(left) + [student_list[0]] + quick_sort_by_grade(right)


# -------------------------------
# BINARY SEARCH (search by ID)
# -------------------------------
def binary_search(student_list, target_id):
    low, high = 0, len(student_list) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if student_list[mid]["id"] == target_id:
            return mid
        elif student_list[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# -------------------------------
# ADD STUDENT
# -------------------------------
def add_student():
    print("\n--- Add Student ---")
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    grade = int(input("Enter Grade: "))

    student = {"id": sid, "name": name, "grade": grade}
    students.append(student)

    activity_log.append(f"Added Student: {sid}")
    print("Student added successfully!\n")


# -------------------------------
# EDIT STUDENT
# -------------------------------
def edit_student():
    print("\n--- Edit Student ---")
    sid = input("Enter Student ID to Edit: ")

    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter New Name: ")
            s["grade"] = int(input("Enter New Grade: "))
            activity_log.append(f"Edited Student: {sid}")
            print("Record updated!\n")
            return

    print("Student not found.\n")


# -------------------------------
# DELETE STUDENT
# -------------------------------
def delete_student():
    print("\n--- Delete Student ---")
    sid = input("Enter Student ID to Delete: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            activity_log.append(f"Deleted Student: {sid}")
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


# -------------------------------
# SEARCH STUDENT (Binary Search)
# -------------------------------
def search_student():
    print("\n--- Search Student by ID ---")

    # Sort list by ID before binary search
    sorted_list = sorted(students, key=lambda x: x["id"])

    sid = input("Enter Student ID: ")
    index = binary_search(sorted_list, sid)

    if index != -1:
        s = sorted_list[index]
        print("\nStudent Found:")
        print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}\n")
    else:
        print("Student not found.\n")


# -------------------------------
# DISPLAY SORTED LIST
# -------------------------------
def display_sorted():
    print("\n--- Sort Options ---")
    print("1. Sort by Name (Bubble Sort)")
    print("2. Sort by Grade (Quick Sort)")
    choice = input("Choose: ")

    if choice == "1":
        sorted_data = bubble_sort_by_name(students.copy())
    elif choice == "2":
        sorted_data = quick_sort_by_grade(students.copy())
    else:
        print("Invalid choice.\n")
        return

    print("\n--- Sorted Student List ---")
    for s in sorted_data:
        print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")
    print()


# -------------------------------
# SHOW ALL STUDENTS
# -------------------------------
def show_all():
    print("\n--- All Student Records ---")
    if not students:
        print("No records available.\n")
        return
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")
    print()


# -------------------------------
# SHOW QUEUE LOGS
# -------------------------------
def show_logs():
    print("\n--- Activity Logs (Queue) ---")
    if not activity_log:
        print("No logs yet.\n")
        return
    for log in activity_log:
        print(log)
    print()


# -------------------------------
# MAIN MENU
# -------------------------------
def main():
    while True:
        print("====== DIGITAL STUDENT INFORMATION MANAGER ======")
        print("1. Add Student")
        print("2. Edit Student")
        print("3. Delete Student")
        print("4. Search Student by ID (Binary Search)")
        print("5. Display Sorted Students")
        print("6. Show All Students")
        print("7. Show Activity Logs (Queue)")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1": add_student()
        elif choice == "2": edit_student()
        elif choice == "3": delete_student()
        elif choice == "4": search_student()
        elif choice == "5": display_sorted()
        elif choice == "6": show_all()
        elif choice == "7": show_logs()
        elif choice == "8":
            print("Exiting Program...")
            break
        else:
            print("Invalid choice, try again.\n")


main()
