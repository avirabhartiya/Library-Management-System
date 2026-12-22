import json 
from datetime import datetime , timedelta
from admin import admin_dashboard

"""1. Issue a book to a student.
2. Check book availability before issuing.
3. Set expected return date.
4. Maintain issue date.
5. Prevent issuing unavailable books.
6. Set a maximum limit of 3 books per student.
7. View all currently issued books.
8. View individual student issue records."""


#ISSUE FUNCTIONS
def issue_book():

    with open("database/student.json" , "r")as f:
        students = json.load(f)

        roll = input("\n      Enter Student Roll Number: ")
        student_found = False

        for i in students:

            if i["roll_no"] == roll:
                student_found = True
                print("\n      Student Found!")
                print("     ","Name:", i["Name"])
                break

        if student_found == False:
            print("\n      Student not found!")
            return

        

    with open("database/books.json" , "r")as f:
        book = json.load(f)

        book_id = input("\n      Enter Book ID : ")
        book_found = False
        
        for i in book:
        
            if i["bookid"] == book_id:
        
                book_found = True
        
                print()
                print("      "," -" * 9)
                print("      ", "|  📒Book Found!  |")
                print("      "," -" * 9)
                print("      book name:", i["book_name"])
                
        
                if i["available"] <= 0:
                    print("      Book not available")
                    break

                issue_date = datetime.today()

                due_date = issue_date + timedelta(days=7)

                print("      Issue Date:", issue_date.strftime("%d-%m-%Y"))
                print("      Due Date:", due_date.strftime("%d-%m-%Y"))

                transaction = {
                                "roll_no": roll,
                                "bookid": book_id,
                                "book_name" : i["book_name"],
                                "issue_date": issue_date.strftime("%d-%m-%Y"),
                                "due_date": due_date.strftime("%d-%m-%Y"),
                                "status": "issued"
                                }

                with open("database/transaction.json" , "r")as f:
                            transactions = json.load(f)

                            count = 0

                            for t in transactions:
                                if t["roll_no"] == roll and t["status"] == "issued":
                                    count += 1

                            if count >= 3:
                                print("      Student can issue only 3 books")
                                return

                transactions.append(transaction)

                with open("database/transaction.json" , "w")as f:
                        json.dump(transactions , f , indent = 4 )


                i["available"] -= 1

                with open("database/books.json", "w") as f:
                    json.dump(book , f, indent=4)

                print("      Book issued successfully!")
                return
            
        if book_found == False:
            print("      book not found!")
            return


    



def view_issued_books():

    with open("database/transaction.json" , "r")as f:
        data = json.load(f)

    for i in data:

        if i["status"] == "issued":
            print("\n      Roll No:", i["roll_no"])
            print("      Book ID:", i["bookid"])
            print("      book_name:", i["book_name"])
            print("      Issue Date:", i["issue_date"])
            print("      Due Date:", i["due_date"])
            print("      -------------------")

   

def student_issue_record():

    roll = input("\n      Enter roll number: ")

    with open("database/transaction.json" , "r")as f:
        data = json.load(f)

    found = False

    for i in data:

        if i["roll_no"] == roll:

            found = True

            print("\n      Roll No:", i["roll_no"])
            print("      Book ID:", i["bookid"])
            print("      book_name:", i["book_name"])
            print("      Issue Date:", i["issue_date"])
            print("      Due Date:", i["due_date"])

    if found == False:
        print("      No records found")

    


#RETURN Functions 

def return_book():

    with open("database/student.json" , "r")as f:
            students = json.load(f)
            
            roll = input("\n      Enter Student Roll Number: ")
            student_found = False
    
            for i in students:
    
                if i["roll_no"] == roll:
                    student_found = True

                    print()
                    print("      "," -" * 9)
                    print("      ", "|  Student Found!  |")
                    print("      "," -" * 9)
                    print("      Name:", i["Name"])
                    break
    
            if student_found == False:
                print("\n      Student not found!")
                return


            with open("database/transaction.json" , "r")as f:
                    transactions = json.load(f)
                    
                    book_id = input("\n      Enter Book ID : ")
                    
                    book_found = False
                     
                    for j in transactions:

                        if j["bookid"] == book_id and j["roll_no"] == roll:
                            if j["status"] == "issued":
                                book_found = True 

                                j["status"] = "returned"
                                j["returned_date"] = datetime.now().strftime("%d-%m-%Y")

                                due = datetime.strptime(j["due_date"],"%d-%m-%Y")
                                returned = datetime.strptime(j["returned_date"],"%d-%m-%Y")

                                days = (returned - due).days

                                if days <= 0:
                                    fine = 0 

                                elif days > 0 and days <= 7:
                                    fine = days * 5 

                        
                                else:
                                    fine = days  * 10

                                j["fine"] = fine 

                                print("      you have to pay fine :" , j["fine"] ,"rupees")
                                 

                                print("\n      Book Returned Successfully!")
                                print()
                                print("      ","✦" * 10 , "RETURN RECEIPT" , "✦" * 10)

                                print("\n      Student Name :", i["Name"])
                                print("      Roll Number  :", roll)
                                print("      Book Name    :", j["book_name"])
                                print("      Book ID      :", book_id)
                                print("      Issue Date   :", j["issue_date"])
                                print("      Due Date     :", j["due_date"])
                                print("      Return Date  :", j["returned_date"])
                                print("      Fine         : Rs.", j["fine"])

                                print("    ","-" * 35)
                                print("      ","     BOOK RETURNED SUCCESSFULLY")
                                print("    ","-"* 35)                        
                                                                                            
                    if book_found == False:
                            print("\n      No active issued record found for this student!")
                            return
                            
                    with open("database/transaction.json" , "w")as f:
                        json.dump(transactions, f , indent = 4 )

                    
                    with open("database/books.json" , "r")as f:
                        detail = json.load(f)

                        for k in detail:

                            if k["bookid"] == book_id:
                                k["available"] += 1 

                    with open("database/books.json" , "w")as f:
                        json.dump(detail , f , indent = 4)



def view_pending_returns():

    with open("database/transaction.json", "r") as f:
        transactions = json.load(f)

        found = False

        print("\n      --- PENDING RETURNS ---")

        for i in transactions:

            if i["status"] == "issued":

                found = True

                print("\n      Roll Number :", i["roll_no"])
                print("      Book Name   :", i["book_name"])
                print("      Book ID     :", i["bookid"])
                print("      Issue Date  :", i["issue_date"])
                print("      Due Date    :", i["due_date"])
                print("      ","-" * 30)

        if found == False:
            print("\n      No Pending Returns!")

    

def view_overdue_books():

    with open("database/transaction.json", "r")as f:
        transactions = json.load(f)

    today = datetime.now().date()

    found = False 

    
    for i in transactions:

        if i["status"] == "issued":

            due = datetime.strptime(i["due_date"] ,"%d-%m-%Y").date()

            if due < today:
                found = True 
                print("\n      Roll Number :", i["roll_no"])
                print("      Book Name   :", i["book_name"])
                print("      Book ID     :", i["bookid"])
                print("      Due Date    :", i["due_date"])
                print("      Late Days   :", (today - due).days)
                print("      ","-" * 30)

    if found == False:
        print("\n      No overdue books")

    


