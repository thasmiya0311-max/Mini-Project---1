class Student:
    def __init__(self,student_id,student_name,age,course_name,marks):
        self.student_id = student_id
        self.student_name = student_name
        self.age = age
        self.course_name = course_name
        self.marks = marks
    def display_student_details(self):
        print("Student details: ")
        print("ID_NO: ", self.student_id)
        print("Name: ", self.student_name)
        print("Age: ", self.age)
        print("Course: ", self.course_name)
        print("Marks: ", self.marks)
    def calculate_total(self):
        return sum(self.marks)
    def calculate_average(self):
        return self.calculate_total()/len(self.marks)
    def calculate_grade(self):
        grade = self.calculate_average()
        if grade >= 90:
            return "Grade Ex"
        elif grade >= 80:
            return " Grade A"
        elif grade >= 70:
            return "Grade B"
        elif grade >= 60: 
            return "Grade C"
        elif grade >= 50:
            return "Grade D"
        elif grade >= 40:
            return "Grade E"
        else:
            return "Fail"
        
students=[]
while True:
    print("=================================")
    print("STUDENT MANAGEMENT SYSTEM")
    print("=================================")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Calculate Result")
    print("7. Display Topper")
    print("8. Display Failed Students")
    print("9. Total Student Count")
    print("10. Exit")

    choice=int(input("Enter your choice from above details: "))

    if choice == 1:
        student_id = int(input("Enter Student ID: "))
        student_name=input("Enter student name: ")
        age=int(input("Enter Student Age: "))
        course_name=input("Enter Course of the Student: ")
        
        marks = []
        for i in range(3):
            mark = int(input(f"Enter Subject {i+1} marks of Student: "))
            marks.append(mark)
        student = Student(student_id,student_name,age,course_name,marks)
        students.append(student)
        print("Strudent Added Successfully.")

    elif choice == 2:
        if len(students) == 0:
            print("No Student Records Found.")
        else:
            for student in students:
                student.display_student_details()
    
    elif choice == 3:
        stu_id = int(input("Enter Student id_no: "))
        found = False

        for student in students:
            if (stu_id == student.student_id):
                print("Student Found.")
                student.display_student_details()
                found = True
                break

        if not found:
            print("Student Record Not Found.")
    
    elif choice == 4:
        stud_id = int(input("Enter ID of an existing Student: "))
        for student in students:
            if (student.student_id == stud_id):
                print("Enter new marks:")
                new_marks = []
                for i in range(3):
                    mark = int(input(f"Enter updated marks of Subject {i+1} of Student: "))
                    new_marks.append(mark)
                student.marks = new_marks
                print("Marks Updated Successfully.")
                break
        else:
            print("Student Not Found.")
        
    elif choice == 5:
        stude_id = int(input("Enter Student ID: "))
        for student in students:
            if (stude_id == student.student_id):
                students.remove(student)
                print("Student Removed Successfully.")
                break
        else:
            print("Student Not Found.")
    
    elif choice == 6:
        for student in students:
            stu_id = int(input("Enter ID of an existing Student: "))

            for student in students:
                if(student.student_id == stu_id):
                    print("Name of Student: ",student.student_name)
                    print("Total Marks Obtained by Student: ",student.calculate_total())
                    print("Average Marks: ",student.calculate_average())
                    print("Grade: ",student.calculate_grade())
                    break
            else:
                print("Student record Not Found.")
    
    elif choice == 7:
        if(len(students) == 0):
            print("No Students Found.")
        else:
            topper = students[0]
            
            for student in students:
                if(student.calculate_average() > topper.calculate_average()):
                    topper = student
            print("Topper of the Class: ")
            print("Name: ",topper.student_name)
            print("Average: ",topper.calculate_average())

    elif choice == 8:
        print("Failed Students: ")

        found = False
        for student in students:
            if(student.calculate_average() < 40):
                print(student.student_name)
                found = True

        if not found:
            print("No Failed Students.")

    elif choice == 9:
        print("Total Students Count: ",len(students))

    elif choice == 10:
        print("Exiting Program.")
        break

    else:
        print("Invalid Choice! Please Enter Correct Choice.")




        







    








    



