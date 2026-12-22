import json
from datetime import datetime ,timedelta
def generate_reports():

    while True:

        print(f"\n   {" " * 3 }{"✦" * 20}")
        print(" " * 5 ,"✦ GENERATE REPORTS ✦")
        print(" " * 5 , "✦" * 20)
        
        print("\n      [1] Total Books Report")
        print("      [2] Total Registered Students Report")
        print("      [3] Issued Books Report")
        print("      [4] Available Books Report")
        print("      [5] Overdue Books Report")
        print("      [6] Most Borrowed Books")
        print("      [7] Most Active Students")
        print("      [8] Total Fine Collected")
        print("      [9] Monthly Issue and Return Report")
        print("      [10] Back to Dashboard")

        choice = int(input("\n      Enter Choice: "))

        if choice == 1:

            with open("database/books.json" , "r")as f:
                data = json.load(f)

                total_books = 0
                for i in data:

                    total_books += i["quantity"]
                print("\n      Total Books " , total_books)

        elif choice == 2:

            with open("database/student.json" , "r")as f:
                data = json.load(f)

                Registered_students = len(data)

                print("\n      Total Registered Students is:" , Registered_students)
                
        elif choice == 3:
            with open("database/transaction.json" , "r")as f:
                data = json.load(f)

                issued_book = 0
                for i in data:

                    if i["status"] == "issued":

                        issued_book += 1

                print("\n      Number of Issued Books : " ,issued_book)

        elif choice == 4:

            with open("database/books.json" , "r")as f:
                data = json.load(f)

                available_book = 0 
                for i in data:
                    available_book += i["available"]

                print("\n      Available Books : " , available_book)

        elif choice == 5:
            with open("database/transaction.json", "r")as f:
                transactions = json.load(f)
            
                today = datetime.now().date()
            
                
                print("\n      Overdue books ")

                overdue_books = 0
                for i in transactions:
            
                    if i["status"] == "issued":
            
                        due = datetime.strptime(i["due_date"] ,"%d-%m-%Y").date()
            
                        if due < today:
                            overdue_books += 1

                print("\n      Overdue books : " , overdue_books)
                                
        elif choice == 6:

            with open("database/transaction.json", "r")as f:
                transactions = json.load(f)

                book_count = {}
                for i in transactions:

                    if i["book_name"] not in book_count:
                        book_count[i["book_name"]] = 1

                    else:
                        book_count[i["book_name"]] += 1

                if book_count:
                        max_count = max(book_count.values())

                else: 
                    print("\n      No borrowing records found!")
                    continue

                for book , count in book_count.items():
                    if count == max_count:
                        
                        print("\n      Most Borrowed Book:", book)
                        print("\n      Times Borrowed:", count)
           
        elif choice == 7:

            with open("database/transaction.json", "r")as f:
                transactions = json.load(f)

                student_count = {}
                for i in transactions:

                    if i["roll_no"] not in student_count:
                        student_count[i["roll_no"]] = 1

                    else:
                        student_count[i["roll_no"]] += 1

                if student_count:
                        max_count = max(student_count.values())

                else: 
                    print("\n      No records found!")
                    break

                for student , count in student_count.items():
                    if count == max_count:


                        
                        print("\n      Most Active Student Roll Num:", student)
                        print("\n      Times :", count)

        elif choice == 8:
            with open("database/transaction.json", "r")as f:
                transactions = json.load(f)

                total_fine = 0

                for i in transactions:

                    total_fine += i.get("fine" , 0)
                print("\n      Total Fine Amount :" , total_fine)
            
        elif choice == 9:

            with open("database/transaction.json", "r") as f:
                transactions = json.load(f)

            month = int(input("\n      Enter Month (1-12): "))
            year = int(input("      Enter Year: "))

            issued = 0
            returned = 0

            for i in transactions:

                issue_date = datetime.strptime(i["issue_date"], "%d-%m-%Y")

                if issue_date.month == month and issue_date.year == year:
                    issued += 1

                if i.get("returned_date"):
                    return_date = datetime.strptime(i["returned_date"], "%d-%m-%Y")

                    if return_date.month == month and return_date.year == year:
                        returned += 1

            print("\n      --- MONTHLY REPORT ---")
            print("      Total Books Issued:", issued)
            print("      Total Books Returned:", returned)

    

        elif choice == 10:
            break
        else:
            print("\nInvalid Choice")



