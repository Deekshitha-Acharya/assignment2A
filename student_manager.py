from student import Student
class StudentManager:
    def __init__(self):
        self.students = []
    def add_student(self,student):
        self.students.append(student)
        print("Student added successfully!")
    def remove_student(self,id):
        for s in self.students:
            if s.id==id:
                self.students.remove(s)
                print("Student removed successfully!")
                return
        print("Student not found!")
    def find_student_by_name(self,name):
        for s in self.students:
            if s.name.lower()==name.lower():
                return s
        return None
    def list_students(self):
        if not self.students:
            print("No students available!")
        else:
            for s in self.students:
                print(s)
    def get_top_scorer(self,subject):
        top_student=None
        top_marks=-1
        for s in self.students:
            if subject in s.score:
                marks=s.score[subject]
                if marks is not None and marks>top_marks:
                    top_marks=marks
                    top_student=s
        return top_student
    def get_department_average(self,department):
        total=0
        count=0
        for s in self.students:
            if s.department==department.upper():
                total+=s.get_average_score()
                count+=1
        if count==0:
            return 0
        return total/count