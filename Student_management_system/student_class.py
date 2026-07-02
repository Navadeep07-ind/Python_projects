class Student:
    def __init__(self,student_id,name,age,branch):
        self.student_id=student_id
        self.name=name
        self.age=age
        self.branch=branch

    def details(self):
        print("ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Branch:",self.branch)
        print("-------------------------")


students=[]

def add_student():
    student_id = input("Enter ID:")
    name=input("Enter Name:")
    age=int(input("Enter Age:"))
    branch=input("Enter Branch:")
    s=Student(student_id,name,age,branch)
    students.append(s)

    with open('student.txt','a') as f:
        f.write(f"{student_id},{name},{age},{branch}\n")


def search_student():
    search_id=input("Enter ID:")
    for s in students:
        if s.student_id==search_id:
            s.details()
            return
    print("Student not found")


def load_students():
    try:
        with open('student.txt','r') as f1:
            for line in f1:
                student_id,name,age,branch = line.strip().split(",")
                s=Student(student_id,name,int(age),branch)
                students.append(s)
    except FileNotFoundError:
        pass
load_students()


def save_students():
    with open('student.txt','w') as f:
        for s in students:
            f.write(f"{s.student_id},{s.name},{s.age},{s.branch}\n")


def delete_student():
    search_id=input("Enter ID:")

    for s in students:
        if s.student_id == search_id:
            students.remove(s)
            save_students()
            print("Student Deleted!!!")
            return
        
    print("Student Not Found!")


def update_student():
    search_id=input("Enter ID:")
    for s in students:
        if s.student_id == search_id:
            print("1.Update Name")
            print("2.Update Age")
            print("3.Update Branch")

            choice=int(input("Enter choice:"))

            if choice==1:
                    s.name=input("Enter Name:")
                    
            elif choice==2:
                    s.age=int(input("Enter Age:"))

            elif choice==3:
                    s.branch=input("Enter Branch:")
            else:
                print("Invalid Choice")
                return
            
            save_students()
            print("Student Updated Successfully")
            return
        
    print("Student Not Found!!")


        
while True:
    print("--- STUDENT MANAGEMENT SYSTEM ---")
    print("       1.Add Student")
    print("       2.View Student")
    print("       3.Search Student")
    print("       4.Update Student")
    print("       5.Delete Student")
    print("       6.Exit")

    choice=int(input("Enter choice:"))
    if choice==1:
        add_student()
    elif choice==2:
        if not students:
            print("No Students Found")
        else:
            for s in students:
                s.details()
    elif choice==3:
        search_student()
    elif choice==4:
        update_student()
    elif choice==5:
        delete_student()
    elif choice==6:
        print("Exited!")
        break
    else:
        print("Invalid Choice!")
        break