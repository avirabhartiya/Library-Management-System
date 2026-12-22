"""     print(" 1. Add new books.")
        print("2. View all books.")
        print("3. Update book information.")
        print("4. Delete books.")
        print("5. Search books by title.")
        print("6. Search books by author.")
        print("7. Search books by ISBN.")
        print("8. Filter books by category.")
        print("9. Manage available book quantities.")

"""
from admin import admin_dashboard 
import json

def addbook():

    # Book ID
    while True:
        bookid = input("\n      Enter bookid: ").strip()

        with open("database/books.json" , "r")as f:
            jsonbook = json.load(f)

            exists = False
            for i in jsonbook:
                if i["bookid"] == bookid:
                    exists = True
                    print("\n      Book ID already exist , Enter valid Id ")
                    
            if not exists:
        
                if len(bookid) == 5 and bookid[:2] == "bk" and bookid[2:].isdigit():
                    break

            
            
                else:
                    print("\n     Invalid Book ID! Format must be bk001 (bk + 3 digits).")


    # ISBN
    while True:
        Isbn = input("\n      Enter ISBN: ").strip()

        if len(Isbn) == 13 and Isbn.isdigit():
            break
        else:
            print("\n      Please enter exactly 13 digits!")


    # Category
    while True:
        category = input("\n      Enter book category: ").strip()

        if category == "":
            print("\n      Category cannot be empty!")

        elif not category.replace(" ", "").isalpha():
            print("\n      Category should contain only letters!")

        else:
            break


    # Book Name
    while True:
        book_name = input("\n      Enter book name: ").strip()

        if book_name == "":
            print("\n      Book name cannot be empty!")
        else:
            break


    # Author Name
    while True:
        author = input("\n      Enter author name: ").strip()

        if author == "":
            print("\n      Author name cannot be empty!")

        elif not author.replace(" ", "").isalpha():
            print("\n      Author name should contain only letters!")

        else:
            break


    # Quantity
    while True:
        try:
            quantity = int(input("\n      Enter quantity: "))

            if quantity <= 0:
                print("\n      Quantity must be greater than 0!")
            else:
                break

        except ValueError:
            print("\n      Please enter a valid whole number!")

    available = quantity

    data = {
        "category" : category,
        "book_name" : book_name,
        "bookid" : bookid,
        "ISBN" : Isbn,
        "author" : author,
        "quantity" : quantity,
        "available": available

    }

   

    with open("database/books.json", "r") as f:
        jsonbook = json.load(f)

    jsonbook.append(data)

    with open("database/books.json", "w" ) as f:
        json.dump(jsonbook , f , indent = 4)
        
        print("\n      Category Added Successfully")

    


def viewbook():
    with open("database/books.json" , "r")as f:
        
        jsonbook = json.load(f)

        
        print("-" *32)

        for i in jsonbook:
            print("\n      Category name :" + i["category"] )
            print("      book_name :" + i["book_name"])
            print("      bookid :" + str(i["bookid"]))
            print("      ISBN :" + str(i["ISBN"]))
            print("      Author :" + str(i["author"]))
            print("      quantity :" + str(i["quantity"]))
            print("      Available :" + str(i["available"]))

            print("-"*32)

            


def update():

    bookid = input("\n      Enter book ID: ")

    with open("database/books.json", "r")as f:
        jsonbook = json.load(f)

    for i in jsonbook:

        if i["bookid"] == bookid:
            print()
            print("      "," -" * 9)
            print("      ", "|  📒Book Found!  |")
            print("      "," -" * 9)

            print("\n      Category:", i["category"])
            print("      Book Name:", i["book_name"])
            print("      ISBN :", i["ISBN"])
            print("      Author:", i["author"])
            print("      Quantity:", i["quantity"])
            print("      Available:", i["available"])

            print("\n      【 What do you want to update ? 】")
            print("      [1] Category")
            print("      [2] Book Name")
            print("      [3] Author")
            print("      [4] Quantity")
            print("      [5] ISBN")

            ch = int(input("Enter the choice : "))

            if ch == 1:
                i["category"] = input("Enter new category: ")
                print("\nUpdated sucessfully")

            elif ch == 2:
                 i["book_name"] = input("Enter new book name: ")
                 print("\n      Update sucessfully")

            elif ch == 3:
                 i["author"] = input("Enter new author: ")
                 print("\n      Updated sucessfully")

            elif ch == 4:
                 i["quantity"] = int(input("Enter new quantity: "))
                 print("\n      Updated sucessfully")

            elif ch == 5:
                i["ISBN"] = input("Enter new ISBN: ")
                print("\n      Updated sucessfully")

            else:
                print("\n      Invalid input")
            break

    with open("database/books.json", "w" ) as f:
            json.dump(jsonbook , f , indent = 4)

    

        
def delete_books():

    bookid = input("\n      Enter book ID: ")
    
    with open("database/books.json", "r")as f:
        jsonbook = json.load(f)

    for i in jsonbook:
    
            if i["bookid"] == bookid:
                jsonbook.remove(i)


    with open("database/books.json", "w" ) as f:
            json.dump(jsonbook , f , indent = 4)
            
    print("\n      Remove book details sucessfully")




def search_by_book_name():

    Book_name = input("\n      Enter book Name: ")
        
    with open("database/books.json" , "r")as f:
        
        jsonbook = json.load(f)

        found = False
        for i in jsonbook:

            if i["book_name"].lower() == Book_name.lower():

                found = True
                print("\n     book found")
                print("\n      Category name :" + i["category"] )
                print("      book_name :" + i["book_name"])
                print("      bookid :" + str(i["bookid"]))
                print("      ISBN :" + str(i["ISBN"]))
                print("      Author :" + str(i["author"]))
                print("      quantity :" + str(i["quantity"]))
                print("      Available :" + str(i["available"]))

        if found == False:
            print("      Book not found ")

    


def search_by_author():

        Author = input("\n      Enter Author name: ")
            
        with open("database/books.json" , "r")as f:
            
            jsonbook = json.load(f)
    
            found = False
            for i in jsonbook:
    
                if i["author"] == Author:
    
                    found = True
                    print()
                    print("      "," -" * 9)
                    print("      ", "|  📒Book Found!  |")
                    print("      "," -" * 9)
                    print("\n      Category name :" + i["category"] )
                    print("      book_name :" + i["book_name"])
                    print("      bookid :" + str(i["bookid"]))
                    print("      ISBN:" + str(i["ISBN"]))
                    print("      Author :" + str(i["author"]))
                    print("      quantity :" + str(i["quantity"]))
                    print("      Available :" + str(i["available"]))
    
            if found == False:
                print("      Book not found ")
    
        
     

def search_by_ISBN():

        Isbn = input("\n      Enter ISBN: ")
            
        with open("database/books.json" , "r")as f:
            
            jsonbook = json.load(f)
    
            found = False
            for i in jsonbook:
    
                if i["ISBN"] == Isbn:
    
                    found = True
                    print()
                    print("      "," -" * 9)
                    print("      ", "|  📒Book Found!  |")
                    print("      "," -" * 9)
                    print("\n      Category name :" + i["category"] )
                    print("      book_name :" + i["book_name"])
                    print("      bookid :" + str(i["bookid"]))
                    print("      ISBN:" + str(i["ISBN"]))
                    print("      Author :" + str(i["author"]))
                    print("      quantity :" + str(i["quantity"]))
                    print("      Available :" + str(i["available"]))
                        
    
            if found == False:
                print("      Book not found ")
    
        


def category_wise():

        category = input("\n      Enter category: ")
            
        with open("database/books.json" , "r")as f:
            
            jsonbook = json.load(f)
    
            found = False
            for i in jsonbook:
    
                if i["category"] == category:
    
                    found = True

                    print(f"\n     ----{category}-----")

                    print()
                    print("      "," -" * 9)
                    print("      ", "|  📒Book Found!  |")
                    print("      "," -" * 9)
                    print("\n      Category name :" + i["category"] )
                    print("      book_name :" + i["book_name"])
                    print("      bookid :" + str(i["bookid"]))
                    print("      ISBN:" +  str(i["ISBN"]))
                    print("      Author :" + str(i["author"]))
                    print("      quantity :" + str(i["quantity"]))
                    print("      Available :" + str(i["available"]))
                        
    
            if found == False:
                print("      Book not found ")
    
        
         

def manage_availability():

    book_id = input("\n      Enter book ID: ")
             
    with open("database/books.json" , "r")as f:
        
        jsonbook = json.load(f)

        found = False 
        for i in jsonbook:
     
            if i["bookid"] == book_id:

                found = True 
                print("\n      Book Name:", i["book_name"])
                print("      Total Quantity:", i["quantity"])
                print("      Available:", i["available"])


                print("\n      [1] Add Copies")
                print("      [2] Remove Copies")

                ch = int(input("\n      Enter choice: "))

                if ch == 1 :
                    qty = int(input("\n      Enter quantity for add: "))

                    if qty > 0:
                         
                        i["quantity"] += qty
                        i["available"] += qty

                    else:
                        print("      Invalid quantity")
                        break

                elif ch == 2:

                    qty = int(input("\n      Enter quantity to remove: "))

                    if qty <= 0 or qty > i["available"]:
                        print("      Cannot remove this quantity")
                         
                     
                    i["quantity"] -= qty
                    i["available"] -= qty

                else:
                    print("      Invalid choice")
                    return 

            if found == False:
                print("      Book ID is not found")
        


        with open("database/books.json", "w" ) as f:
            json.dump(jsonbook , f , indent = 4)
                    
        print("\n      Edit book quantity sucessfully")
        
        
        

                        

     

     
    
                 

     


     
    

    


                









        

        









    