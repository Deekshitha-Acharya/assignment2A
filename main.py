from student import Student,GraduateStudent
from student_manager import StudentManager

manager=StudentManager()
while True:
    print("\n========Student Performance Tracker========\n1. Add Student\n2. Remove Student\n3. Search by Name\n4. Add Scores\n5. List All Students\n6. Top Scorer in Subject\n7. Department Average\n8. Exit\n===========================================")
    o=input("Enter choice: ")
    if o=="1":
        while True:
            id=int(input("Enter student ID: "))
            if any(s.id == id for s in manager.students):
                print(f"ID {id} already exists! Please give a unique ID.\n")
                continue
            else:
                break
        name=input("Enter name: ")
        dept=input("Enter department: ").upper()
        if dept not in ["BBA","BCOM","BSC","BCA"]:
            print("This department is not available \n Available departments are:BBA, BCOM, BSC, BCA")
            continue
        has_thesis=input("Have you done the thesis? (yes/no): ").lower()
        if has_thesis=="yes" or has_thesis=="no":
            pass
        else:
            print("Please enter YES or NO!!")
            continue
        if has_thesis=="yes":
            thesis = input("Enter thesis title: ")
            s=GraduateStudent(id,name,dept,thesis)
        else:
            s = Student(id,name,dept)
        manager.add_student(s)
    elif o=="2":
        id=int(input("Enter student ID to remove: "))
        manager.remove_student(id)
    elif o=="3":
        name=input("Enter student name to search: ")
        s=manager.find_student_by_name(name)
        if s:
            print(s)
        else:
            print("Student not found!")
    elif o=="4":
        id=int(input("Enter student ID to add scores: "))
        for s in manager.students:
            if s.id==id:
                s.add_score()
                break
        else:
            print("student not found")
    elif o=="5":
        manager.list_students()
    elif o=="6":
        subject=input("Enter subject: ").capitalize()
        topper=manager.get_top_scorer(subject)
        if topper:
            print(f"Topper in {subject}: {topper.name}, Marks:{topper.score[subject]}")
        else:
            print("No scores available for this subject.")
    elif o=="7":
        dept=input("Enter department: ")
        avg=manager.get_department_average(dept)
        if avg==0:
            print("No students in this department.")
        else:
            print(f"Department Average: {avg:.2f}")
    elif o=="8":
        exit()
    else:
        print("Invalid choice, try again.")