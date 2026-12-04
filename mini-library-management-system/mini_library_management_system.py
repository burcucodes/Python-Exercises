# Project 6: Mini Library Management System

# Create a dictionary to store books and their statuses

library={
    "Python101":"Available",
    "Data science":"Available",
    "Algorithms":"Available"
    }

borrowed_books = set()
#Display the menu options


menu_selection = ""
while menu_selection != "5":
 
 print("""
    1 - Add book
    2 - Borrow Book
    3 - Return Book
    4 - View All Books
    5 - Exit""")

 menu_selection=int(input("Choose an option:"))  #input satırı da while dongusu içinde olmalıdır.

# 1- Add book

 if menu_selection == 1:
    book_name=input("Enter book name:")

    #Check if the bool already exists
    if book_name in library:
        print("This book already exists!")
    else:
        library[book_name]="Available" 
        print(f"{book_name} added successfully!")

        

# 2 - Borrow book 
    

 elif menu_selection == 2:
    book_name=input("Enter the book you want to borrow:")

    
    if book_name not in library:
         print("This book does not exist")

    elif library[book_name] == "Borrowed":
            print("This book is already borrowed!")
    
    else:
            borrowed_book = book_name

            library[borrowed_book] = "Borrowed"
            borrowed_books.add(borrowed_book)

            print(f"{borrowed_book} borrowed successfully!")


# 3 - Return Book
 elif menu_selection == 3:
      book_name = input("Enter the book you want to return:")

      if book_name not in library:
       print("This book does not exist")

      elif book_name not in borrowed_books:
        print("This book has not been borrowed!")

      else:
            borrowed_book = book_name

            library[borrowed_book] = "Available"
            borrowed_books.remove(borrowed_book)

            print(f"{borrowed_book} returned successfully!")

 # 4 - View All Books

 elif menu_selection == 4:

        print("\n===== ALL BOOKS =====")

        # Display all books and their statuses

        for book, status in library.items():
            print(f"{book}: {status}")


# Calculate library statistics

        total_books = len(library)
        total_borrowed = len(borrowed_books)
        available_books = total_books - total_borrowed

        print("\n===== LIBRARY STATISTICS =====")
        print(f"Total books: {total_books}")
        print(f"Available books: {available_books}")
        print(f"Borrowed books: {total_borrowed}")

 # 5 - Exit

 elif menu_selection == 5:

        print("Thank you for using the library system. Goodbye!")





           



     







