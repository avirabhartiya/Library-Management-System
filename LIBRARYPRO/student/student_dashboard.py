from student import book_operations

def options(roll_num):

    while True:

        print("\n" +  "=" * 35)
        print("          STUDENT DASHBOARD")
        print( "=" * 35)

        print("      [1] View All Books")
        print("      [2] Search Books")
        print("      [3] View Available Books")
        print("      [4] My Issued Books")
        print("      [5] My Borrowing History")
        print("      [6] Check Pending Fines")
        print("      [7] My Profile")
        print("      [8] Logout")

        print("=" * 35)

        choice = int(input("\n      Enter your Choice: "))

        if choice == 1:

            book_operations.view_all_books()
            
        elif choice == 2:
            book_operations.search_books()

        elif choice == 3:
            book_operations.view_available_books()

        elif choice == 4:
            book_operations.my_issued_book(roll_num)

        elif choice == 5:
            book_operations.my_borrowing_book(roll_num)

        elif choice == 6:
            book_operations.check_pending_fines(roll_num)

        elif choice == 7:
            book_operations.my_profile(roll_num)

        elif choice == 8:
            print("\n      Exit...")
            return 

        else:
            print("\n      Invalide choice ")

        

