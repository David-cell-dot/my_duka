from datetime import datetime
today=datetime.today()
print(today)

class Student:
    def __init__(self,name,student_no,course):
        self.name=name
        self.student_no=student_no
        self.course=course


    def study(self,unit):
        print(f"{self.name} studies {unit}")

    def sleeps(self,time):
        print(f"{self.name} sleeps{time}")

    def eats(self,food):
        print(f"{self.name} eats  {food}")

    def get_details(self):
        print("user details")
        print(f"Name:{self.name}-student No:{self.student_no}-course:{self.course}")
        print(".................")
    def close_account(self):
        print(f"{self.name} close_account")


# object1
student1=Student("jack","s101","computer science")
print(type(student1))
print(student1.get_details())
student1.get_details()
student1.study("web development")
student1.study("10pm")
student1.eats("apples")
student1.get_details()
student1.close_account()

#object2
student2=Student("Dan","s104","Data science")
print(student2.get_details())
student2.get_details()
student2.study("veterinary")
student2.study("1pm")
student2.eats("cakes")
student2.get_details()
student2.close_account()
    


    