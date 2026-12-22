from admin import admin_dashboard
from student import student_dashboard 
import login 
import json 
import re



def validate(eml , pas):

    with open("database/admin.json" , "r")as f:
        data = json.load(f)

        found = False
        for i in data:

            if i["email"] == eml and i["password"] == pas:
                found = True
                print("\n      Admin login successfully")

                admin_dashboard.options()
                
                return True 

    
    if found == False:
        print("       ✖ Invalid Email and Password ✖")
        print("      ","-" * 30)
        return False


    
def register():
        
        print("\n      Fill your details first ")
        Name = input("\n      Enter your name: ")

        eml = input("\n      Enter email: ")
        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,7}"
        valid = re.match(pattern, eml)

        
        if valid:
            print("      ✔︎Valid email.")

            roll_no = input("\n      Enter Roll Number:")
            
            while True:
                Contact = input("      Enter Phone Number:")
                if len(Contact) == 10 and Contact.isdigit():
                    break
                else:
                    print("      Enter 10 Digit number")

            password = input("      Enter Password:")
            Confirm =  input("      Confirm Password:")

        
            

            if password == Confirm:


                data = {
                        "Name" : Name,
                        "email" : eml,
                        "roll_no" : roll_no,
                        "Contact" :Contact,
                        "password" : password,
                }


                with open("database/student.json" , "r")as f:
                    jsonst = json.load(f)
                    
                jsonst.append(data)

                with open("database/student.json" , "w" )as f:
                    json.dump(jsonst , f , indent = 4)
                    
                    print("\n      student detail add sucessfully") 

            else:
                print("\n      Not match with password")

        else:
            print("\n      Invalid Email")

        
                    


def student_login():

    Name = input("\n      Enter your name: ")
    pas = input("\n      Enter Password:")

    with open("database/student.json" , "r")as f:
        s = json.load(f)

    found = False

    for i in s:
        if i["Name"].lower() == Name.lower() and i["password"] == pas:
            found = True

            if i.get("status" , "active") == "active" :
                if i.get("block_status" , "unblocked") == "unblocked":
                    print("\n      LOGIN SUCCESSFULLY")

                    while True:
                        print("    [1] Change Password")
                        print("    [2] View Profile")
                        print("    [3] Update student detail")
                        print("    [4] Student Dashboard")
                        print("    [5] Exit")

                        ch = int(input("\n    Enter your choice: "))

                        if ch == 1:
                        
                            login.change_password()
                        
                        elif ch == 2:
                        
                            login.view_profile()
                        
                        elif ch == 3:
                        
                            login.update_student_detail()

                        elif ch == 4:

                            student_dashboard.options(i["roll_no"])

                        elif ch == 5:
                            break

                        else: 
                            
                            return 

                else:
                    print("\n      Your Account is blocked!")

            else:
                print("\n      Your Account is inactive!")

    if found == False:
        print("\n      User Not Register Earlier")

            
def change_password():

    Name = input("\n      Enter your name: ")
    pas = input("      Enter Password:")
    

    with open("database/student.json" , "r")as f:
            s = json.load(f)

    found = False

    for i in s:
        if i["Name"].lower() == Name.lower() and i["password"] == pas:
                
                found = True

                changed_pas = input("\n      Enter the pass: ")
                confirm_pas = input("      Enter confirm pass: ")

                if changed_pas == confirm_pas:
                    i["password"] = changed_pas

                    with open("database/student.json" , "w")as f:
                        json.dump(s ,f , indent = 4)

                    print("\n      password changed sucessfully")

                else:
                    print("\n      New password and confirm password do not match")
                break

    if found == False:
        print("\n      Invalid Password or username")
        
                

        

def view_profile():

    roll_num = int(input("\n    Enter roll num: "))

    with open("database/student.json" , "r")as f:
        s = json.load(f)

    for i in s:

        if i["roll_no"] == roll_num:
            print("\n      ----- STUDENT PROFILE -----")
            print("      Name:", i["Name"])
            print("      Email:", i["email"])
            print("      roll_no:", i["roll_no"])
            print("      Contact:", i["Contact"])

        else:
            print("\n      User not found")
        break




def update_student_detail():

    roll_num = int(input("\n      Enter roll num: "))
    
    with open("database/student.json" , "r")as f:
        s = json.load(f)
    
    for i in s:
    
        if i["roll_no"] == roll_num:
            print("\n      ----- STUDENT PROFILE -----")
            print("      Name:", i["Name"])
            print("      Email:", i["email"])
            print("      roll_no:", i["roll_no"])
            print("      Contact:", i["Contact"])

            print("\n      What do you want to update?")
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
                json.dump(s, f, indent=4)

            print("\n      Student Details Updated Successfully!")
            break

        


    

def activate_deactivate_student():

    roll_num = int(input("\n      Enter student roll number: "))

    with open("database/student.json", "r") as f:
        student = json.load(f)

    for i in student:

        if i["roll_no"] == roll_num:

            print("      [1] Activate Student")
            print("      [2] Deactivate Student")

            choice = int(input("\n      Enter your choice: "))

            if choice == 1:
                i["status"] = "active"
                print("\n      Student Account Activated!")

            elif choice == 2:
                i["status"] = "inactive"
                print("\n      Student Account Deactivated!")

            else:
                print("\n      Invalid Choice!")
                return

            with open("database/student.json", "w") as f:
                json.dump(student, f, indent=4)

            return

    print("\n      Student Not Found!")




    

        



     

     

        

