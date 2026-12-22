
import login




print( "=" * 32)
print(" 📚 LIBRARY MANAGEMENT SYSTEM 📚 ")
print( "=" * 32)

while True:

    print()
    print(" "* 5 , "Welcome to Library ")
    print(" "* 5 , "[1] Admin Login ")
    print(" "* 5 , "[2] Student Portal ")
    print(" "* 5 , "[3] Exit")


    print("-"*32)
    choice = int(input("      Enter Your Choice: "))
    print("-"*32)

    if choice == 1 :

        print("\n      ---WELCOME ADMIN---")
        eml = input("\n      Enter Email : ")
        pas = input("      Enter password: ")
        
        login.validate(eml , pas)

        
       

    elif choice == 2:

        while True:
            print()
            print(" " * 5 ,"*" * 5 , "WELCOME STUDENT" , "*" * 5)

            print("\n","   [1] Registration ")
            print("    [2] Login")
            print("    [3] Exit")
            

            ch = int(input("\n      Enter your choice: "))

            if ch == 1:

                login.register()

            elif ch == 2:

                login.student_login()

            
            elif ch == 3:

                break

            else:
                print("\n      Invalid choice")
             

    elif choice == 3:
        print("\n      Program Exiting....")
        break

    else:
        print("\n      Invalid choice")
            

            




