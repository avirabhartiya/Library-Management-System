import json
from admin import admin_dashboard

"""1. View all registered students.
2. Search student by name or ID.
3. Update student information.
4. View individual borrowing history.
5. View currently issued books.
6. Block or unblock student accounts."""


def view_student():

    with open("database/student.json" , "r")as f:
        detail = json.load(f)

        print("\n      ---STUDENT DETAILS---")
        for i in detail:

            
            print("\n      Name:", i["Name"])
            print("      Email:", i["email"])
            print("      roll_no:", i["roll_no"])
            print("      Contact:", i["Contact"])



        
def search_student():


    with open("database/student.json" , "r")as f:
        detail = json.load(f)

        print("\n      ---Search student by roll or name---")

        print("\n      [1] By Name")
        print("      [2] By roll_no")

        ch = int(input("\n      Enter choice: "))

        found = False
        if ch == 1:

            Name = input("\n      Enter Name: ")

            for i in detail:

                if i["Name"] == Name:

                    print("\n      Name:", i["Name"])
                    print("      Email:", i["email"])
                    print("      roll_no:", i["roll_no"])
                    print("      Contact:", i["Contact"])

                    found = True
                    break

        elif ch == 2:

            roll_num = input("\n      Enter roll number: ")

            for i in detail:

                if i["roll_no"] == roll_num:

                    print("\n      Name:", i["Name"])
                    print("      Email:", i["email"])
                    print("      roll_no:", i["roll_no"])
                    print("      Contact:", i["Contact"])

                    found = True
                    break
        else:
            print("\n      Invalid choice!")
      
        if found == False:
            print("      No record found")
        
                       


def update_student_info():


    roll_num = input("\n      Enter your Roll number: ")
    with open("database/student.json" , "r")as f:
        detail = json.load(f)

        found = False
        for i in detail:

            if i["roll_no"] == roll_num:

                found = True
                print("\n      ----- STUDENT PROFILE -----")
                print("\n      Name:", i["Name"])
                print("      Email:", i["email"])
                print("      roll_no:", i["roll_no"])
                print("      Contact:", i["Contact"])

                print("\n     【 What do you want to update ? 】")
                print("      [1] Name")
                print("      [2] Email")
                print("      [3] Contact")

                choice = int(input("\n      Enter your choice: "))

                if choice == 1:
                    i["Name"] = input("\n      Enter new name: ")

                elif choice == 2:
                    i["email"] = input("\n      Enter new email: ")

                elif choice == 3:
                    i["Contact"] = input("\n      Enter new contact: ")
                else:
                    print("\n      Invalid choices")

                with open("database/student.json", "w") as f:
                    json.dump(detail , f, indent=4)

                print("\n      Student Details Updated Successfully!")
                break

        if found == False:
            print("\n      Student not Found")

    


def view_individual_borrowing_history():

    roll_num = input("\n      Enter your Roll Number: ")

    with open("database/transaction.json" , "r")as f:
        data = json.load(f)

        found = False
        for i in data:
  
            if i["roll_no"] == roll_num:

                found = True

                
                print("\n      Book Name: " , i["book_name"])
                print("      Book Id: " , i["bookid"])
                print("      Issue Date: " , i["issue_date"])
                print("      Due Date: " , i["due_date"])
                print("      Return Date: " , i.get("returned_date" , "Not Returned"))
                print("      Status: " , i["status"])
                print("      Fine  RS.: ",i.get("fine" , 0))
                print("      ","♒︎" * 30)

        if found == False:
            print("\n      No Borrowing History Found!")

    


def view_currently_issued_books():

    with open("database/transaction.json" , "r")as f:
        data = json.load(f)

        found = False
        for i in data:

            if i["status"] == "issued":

                found = True

                print("\n      Roll Number: " , i["roll_no"])
                print("      Book Name: " , i["book_name"])
                print("      Book Id: " , i["bookid"])
                print("      Issue Date: " , i["issue_date"])
                print("      Due Date: " , i["due_date"])

        if found == False:
            print("\n      No Books Currently Issued!")

    

    
def Block_Unblock_student():

    roll_num = input("\n      Enter student roll number: ")

    with open("database/student.json", "r") as f:
        student = json.load(f)

    for i in student:

        if i["roll_no"] == roll_num:

            print("\n      [1] Block Student")
            print("      [2] Unblock Student")

            choice = int(input("\n      Enter your choice: "))

            if choice == 1:
                i["block_status"] = "blocked"
                print("\n      Student Account Blocked!")

            elif choice == 2:
                i["block_status"] = "unblocked"
                print("\n      Student Account Unblocked!")

            else:
                print("\n      Invalid Choice!")
                return

            with open("database/student.json", "w") as f:
                json.dump(student, f, indent=4)

            return

    print("\n      Student Not Found!")

    




    

        



     

     

        








        

        