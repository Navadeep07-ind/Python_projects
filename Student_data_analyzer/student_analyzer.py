import pandas as pd

df=pd.read_csv("students.csv")
print("-----STUDENT ANALYZER-----")


while True:
    
    print("\n1.View Students")
    print("2.Total Students")
    print("3.Average Age")
    print("4.Oldest Student")
    print("5.Youngest Student")
    print("6.Students by Branch")
    print("7.Sort Students By Age")
    print("8.Exit")
    
    choice=int(input("Enter choice:"))
    
    if choice==1:
        print(df)
        
    elif choice==2:
        print("Total Students:",len(df))
        
    elif choice==3:
        avg=df["Age"].mean()
        print("Average Age:",avg)
        
    elif choice==4:
        oldest_student=df[df["Age"]==df["Age"].max()]
        print("\nOldest student\n",oldest_student)
        
    elif choice==5:
        youngest_student=df[df["Age"]==df["Age"].min()]
        print("\nYoungest student\n",youngest_student)
        
    elif choice==6:
        Branch=input("Enter Branch:").upper()
        student=df[df["Branch"]==Branch]
        if student.empty:
            print("No Student Found!")
        else:
            print(student)
        
    elif choice==7:
        print("1.Ascending")
        print("2.Descending")
        order=int(input("Choose Order:"))
        
        if order==1:
            sorted_students=df.sort_values(["Age"])
            print(sorted_students)
            
        elif order==2:
            sorted_students=df.sort_values(["Age"],ascending=False)
            print(sorted_students)
            
        else:
            print("Invalid Order!")
            
    elif choice==8:
        print("Exited!")
        break
    
    else:
        print("Invalid Choice!")