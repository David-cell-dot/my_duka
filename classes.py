class Student:
    def __init__(self,name,student_no,course):
        self.name=name
        self.student_no=student_no
        self.course=course


    def curious(self):
     print(f"{self.name}  is curious")

    def play(self,games):
         print(f"{self.name} plays  {games}")

    def study(self,unit):
        print(f"{self.name} studies {unit}")



    def sleeps(self,time):
        print(f"{self.name} sleeps at {time}")

    def eats(self,food):
        print(f"{self.name} eats {food}")



    def  walk(self):
        print(f"{self.name} walks")


    def runs(self):
        print(f"{self.name} runs")

    def get_details(self):
        print("user details")
        print(f"Name:{self.name}-Student No.{self.student_no}-course.{self.course}")
        print("----------------------")



#object1
student1=Student("jack","S101","computer science")
print(type(student1))
print(student1.name)
print(student1.student_no)
print(student1.course)
student1.study("web development")
student1.walk()
student1.eats("Apple")
student1.sleeps("8pm")
student1.runs()
student1.curious()
student1.play ("football")


#object2
student2=Student("jane","s102","data science")
print(type(student2))
print(student2.name)
print(student2.student_no)
print(student2.course)
student2.study("OOP")
student2.walk()
student2.eats("mangoes")
student2.sleeps("10pm")
student2.runs()
student2.curious()
student2.play("basketball")
       
   