#Exercise1: 
#1. Create a Student class
#2.Create three student objects with different names

class Student:
    def __init__(self, name):
        self.name = name
        print(f"Student {self.name} has been created.")

    def __del__(self):
        print(f"Student {self.name} has been deleted.")

student1 = Student("Waffy")
student2 = Student("Illin")  
student3 = Student("Sidrat")   
