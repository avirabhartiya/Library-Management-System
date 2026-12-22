from admin import book_operation , student_operation , issue_return , reports

def options():


    while True:

        print("-" * 32)
        
        print("\n      [1] Manage Books ")
        print("      [2] Manage Students ")
        print("      [3] Issue Book ")
        print("      [4] Return Book ")
        print("      [5] View Issued Books ")
        print("      [6] View Overdue Books ")
        print("      [7] Search Books")
        print("      [8] Generate Reports")
        print("      [9] Logout")

        print("-" * 32)

        choice = int(input("\n      Enter your choice: "))

        if choice == 1:
            while True:

                print(f"\n{" " * 5 }{ "✫ " * 11}")
                print(" " * 5, "✫  BOOK MANAGEMENT  ✫")
                print(" " * 6 , "✫ " * 11)
                
                print("\n      [1] Add New Books")
                print("      [2] View All Books")
                print("      [3] Update Book Information")
                print("      [4] Delete Books")
                print("      [5] Search Books by Title")
                print("      [6] Search Books by Author")
                print("      [7] Search Books by ISBN")
                print("      [8] Filter Books by Category")
                print("      [9] Manage Available Book Quantities")
                print("      [10] Back to Dashboard")

                ch = int(input("\n      Enter your choice : "))

                if ch == 1:

                    book_operation.addbook()

                elif ch == 2:
                    book_operation.viewbook()

                elif ch == 3:
                    book_operation.update()

                elif ch == 4:
                    book_operation.delete_books()

                elif ch == 5:
                    book_operation.search_by_book_name()

                elif ch == 6:
                    book_operation.search_by_author()

                elif ch == 7:

                    book_operation.search_by_ISBN()

                elif ch == 8:

                    book_operation.category_wise()

                elif ch == 9:
                    book_operation.manage_availability()

                
                elif ch == 10:
                    print("      Back to Dashboard")
                    break 

                else:
                    print("Invalid Choice")

        elif choice == 2 :

            while True:

                print(f"\n{" " * 5 }{ "✻ " * 12}")
                print(" " * 5, "✻ STUDENT MANAGEMENT  ✻")
                print(" " * 6 , "✻ " * 12)

                print("\n      [1] View All Registered Students")
                print("      [2] Search Student by Name or ID")
                print("      [3] Update Student Information")
                print("      [4] View Individual Borrowing History")
                print("      [5] View Currently Issued Books")
                print("      [6] Block / Unblock Account")
                print("      [7] Back to Dashboard")



                ch = int(input("\n      Enter your choice : "))

                if ch == 1:

                    student_operation.view_student()

                elif ch == 2:
                    student_operation.search_student()

                elif ch == 3:
                    student_operation.update_student_info()

                elif ch == 4:

                    student_operation.view_individual_borrowing_history()
                
                elif ch == 5:
                    student_operation.view_currently_issued_books()

                elif ch == 6:
                    student_operation.Block_Unblock_student()
            
                elif ch == 7:
                    break 

                else:
                    print("\n      Invalid Choice")
                    
                    

            
            

        elif choice == 3:

            print(f"\n{" " * 5 } { "✶" * 25}")
            print(" " * 5 , "✶ Book Issue Management ✶")
            print(" " * 5 , "✶" * 25)

            print("\n      [1] Issue Books")
            print("      [2] View All Currently Issued Books")
            print("      [3] View Individual Student Issue Records")
            print("      [4] Back to Dashboard")
                        

            ch = int(input("\n      Enter your choice: "))
            if ch == 1:

                issue_return.issue_book()

            

            elif ch == 2:

                issue_return.view_issued_books()

            elif ch == 3:

                issue_return.student_issue_record()

            else:
                return 

        elif choice == 4:

            print(f"\n{" " * 5 } { "✧" * 28}")
            print(" " * 5 , "✧  Book Return Management  ✧")
            print(" " * 5 , "✧" * 28)

            print("\n      [1] Return books")
            print("      [2] View pending returns")
            print("      [3] Back to Dashboard")
            
            
            ch = int(input("\n      Enter your choice: "))

            if ch == 1:

                issue_return.return_book()


            elif ch == 2:

                issue_return.view_pending_returns()

            else:
                return 

        elif choice == 5:

            print("\n      [1] View all currently issued books.")
            print("      [2] View individual student issue records")
            print("      [3] Back to Dashboard")

            ch = int(input("\n      Enter choice: "))

            if ch == 1:
            
                issue_return.view_issued_books()
            
            elif ch == 2:
            
                issue_return.student_issue_record()
            
            
            else:
                return  
            
        elif choice == 6:


            print("\n"," " * 5 ,"✩ View overdue books ✩")

            issue_return.view_overdue_books()
                    
        elif choice == 7:

            print("\n      SEARCH BOOKS")

            print("\n      [1] Search by Book name")
            print("      [2] Search by Author")
            print("      [3] Search by ISBN")
            print("      [4] Back to Dashboard")

            ch = int(input("\nEnter Choice: "))

            if ch == 1:
                book_operation.search_by_book_name()

            elif ch == 2:

                book_operation.search_by_author()

            elif ch == 3:

                book_operation.search_by_ISBN()

            elif ch == 4:
                return 

        elif choice == 8:

            reports.generate_reports()

        elif choice == 9:
            print("\n      Logout Admin..")
            break
            
        else:
            print("\n      Invalid Choice")

            


