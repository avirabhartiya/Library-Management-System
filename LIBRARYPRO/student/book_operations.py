import json

"""print("1. View All Book")
    print("2. Search Book")
    print("3. View Available Book")
    print("4. My Issued Books")
    print("5. My Borrowing History")
    print("6. Check Pending Fines")
    print("7. My Profile")
    print("8. Logout")
"""

def view_all_books():

    with open("database/books.json" , "r")as f:
        data = json.load(f)

        print("\n      ----ALL BOOKS----")
        for i in data:

            print("\n      Book Id : " , i["bookid"])
            print("      Book Name : " , i["book_name"])
            print("      Author Name : " , i["author"])
            print("      category : " , i["category"])
            print("      ISBN : " , i["ISBN"])
            print("      Total Quantity : " , i["quantity"])
            print("      Available copies : " , i["available"])
            print("      ","-" * 20)

def search_books():

        print("\n      [1] Search By Book Name ")
        print("      [2] Search By Author ")
        print("      [3] Search By ISBN ")
        print("      [4] Back")

        ch = int(input("\n      Enter your choice: "))

        if ch == 1 :

            Book_name = input("\n      Enter book Name: ")
            
            with open("database/books.json" , "r")as f:
                
                jsonbook = json.load(f)
        
                found = False
                for i in jsonbook:
        
                    if i["book_name"].lower() == Book_name.lower():
        
                        found = True
                        print("\n      Book found")
                        print("\n      Category name :" + i["category"] )
                        print("      book_name :" + i["book_name"])
                        print("      bookid :" + str(i["bookid"]))
                        print("      ISBN :" + str(i["ISBN"]))
                        print("      Author :" + str(i["author"]))
                        print("      quantity :" + str(i["quantity"]))
                        print("      Available :" + str(i["available"]))
        
                if found == False:
                    print("\n      Book not found ")
        
            
        elif ch == 2:

            Author = input("\n      Enter Author name: ")
                
            with open("database/books.json" , "r")as f:
               
                jsonbook = json.load(f)
        
                found = False
                for i in jsonbook:
        
                    if i["author"].lower() == Author.lower():
        
                        found = True
                        print("\n      Book found")
                        print("\n      Category name :" + i["category"] )
                        print("      book_name :" + i["book_name"])
                        print("      bookid :" + str(i["bookid"]))
                        print("      ISBN:" + str(i["ISBN"]))
                        print("      Author :" + str(i["author"]))
                        print("      quantity :" + str(i["quantity"]))
                        print("      Available :" + str(i["available"]))
        
                if found == False:
                    print("\n      Book not found ")
        
            
         
    
        elif ch == 3:
    
            Isbn = input("\n      Enter ISBN: ")
                
            with open("database/books.json" , "r")as f:
               
                jsonbook = json.load(f)
        
                found = False
                for i in jsonbook:
        
                    if i["ISBN"] == Isbn:
        
                        found = True

                        print()
                        print("      "," -" * 9)
                        print("      ", "| 📒Book Found!  |")
                        print("      "," -" * 9)
                        
                        print("\n      Category name :" + i["category"] )
                        print("      book_name :" + i["book_name"])
                        print("      bookid :" + str(i["bookid"]))
                        print("      ISBN:" + str(i["ISBN"]))
                        print("      Author :" + str(i["author"]))
                        print("      quantity :" + str(i["quantity"]))
                        print("      Available :" + str(i["available"]))
                            
        
                if found == False:
                    print("\n      Book not found ")
        elif ch == 4:
            return 


def view_available_books():
             
    with open("database/books.json" , "r")as f:
        
        jsonbook = json.load(f)

        found = False
        for i in jsonbook:
     
            if i["available"] > 0: 
                found = True
                print("\n      Book Name :", i["book_name"])
                print("      Total Quantity :", i["quantity"])
                print("      Available :", i["available"])

        if found == False:
            print("\n      No book is available currently")

def my_issued_book(roll_num):

    
    with open("database/transaction.json", "r")as f:
        data = json.load(f)

        found = False
        print("\n      ----Issued Books----")
        for i in data:

            if i["roll_no"] == roll_num and i["status"] == "issued":
                found = True

                print("\n      Book Name : " , i["book_name"])
                print("      Book Id : " , i["bookid"])
                print("      Issue Date : " , i["issue_date"])
                print("      Due Date : " , i["due_date"])

        if found == False:
            print("\n      No Book Currently Issued ")

        
def my_borrowing_book(roll_num):

    
    with open("database/transaction.json", "r")as f:
        data = json.load(f)

        found = False
        for i in data:

            if i["roll_no"] == roll_num :
                found = True

                print("\n      Book Name : " , i["book_name"])
                print("      Book Id : " , i["bookid"])
                print("      Issue Date : " , i["issue_date"])
                print("      Due Date : " , i["due_date"])
                print("      Return Date : " , i.get("returned_date" , "Not Returned"))
                print("      Fine  : " , i.get("fine" , 0))

        if found == False:
            print("\n      No Borrowing History Found")


def check_pending_fines(roll_num):

    
    with open("database/transaction.json", "r")as f:
        data = json.load(f)

        found = False
        for i in data:

            if i["roll_no"] == roll_num and i.get("fine" , 0) > 0:
                    
                    found = True

                    print("\n      Book Name : " , i["book_name"])
                    print("      Book Id : " , i["bookid"])
                    
                    print("      Fine  " , i.get("fine" , 0))

        if found == False:
            print("\n      No Pending Fine")


def my_profile(roll_num):


    with open("database/student.json", "r")as f:
        data = json.load(f)

        found = False
        for i in data:

            if i["roll_no"] == roll_num :
                    
                    found = True

                    print("\n      Name : " , i["Name"])
                    print("      Roll Num : " , i["roll_no"])
                    print("      Email : " , i["email"])
                    print("      Contact Num :" , i["Contact"])
                    print("      Account status :" , i.get("status" , "active"))
                   
        if found == False:

            print("\n      Student profile not Found")


