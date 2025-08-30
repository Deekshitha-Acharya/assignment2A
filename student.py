dep_available={"BBA":["Management","Accounting","Economis"],"BCOM":["Commerce","Finance","Taxation"],"BSC":["Computer","Mathematics","Statistics"],"BCA":["Programming","Database","Networking"]}
class Student:
    def __init__(self,id,name,department):
        self.id=id
        self.name=name
        self.department=department.upper()
        self.score={}
        if self.department not in dep_available:
            raise ValueError("This department is not available \n Available departments are:BBA, BCOM, BSC, BCA")
    def add_score(self):
        if self.department in dep_available:
            for sub in dep_available[self.department]:
                marks=int(input(f"Enter the marks in {sub}:"))
                self.score[sub]=marks
        else:
            print("This couese is not avilable!")
    def get_average_score(self):
        if len(self.score) ==0:
            return 0
        else:
            return float(sum(self.score.values())/len(self.score))
    def __str__(self):
        return f"Details:- ID:{self.id}, Name:{self.name}, Department:{self.department}, Percentage:{self.get_average_score()}"

class GraduateStudent(Student):  
    def __init__(self,id,name,department,thesis_title):
        super().__init__(id,name,department)
        self.thesis_title=thesis_title
    def __str__(self):
        return f"Details:- ID:{self.id}, Name:{self.name}, Department:{self.department}, Thesis:{self.thesis_title}, Percentage:{self.get_average_score()}"