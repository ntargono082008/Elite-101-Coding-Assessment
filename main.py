from library_books import library_books
from datetime import datetime, timedelta

# -------- Level 1 --------
# TODO: Create a function to view all books that are currently available
# Output should include book ID, title, and author
def view_books():
    print("Show Libray Books")
    print("--------------------------------")
    for book in library_books: #for loop call each item
        print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}") #variable "book" creates a dictionary
    print("--------------------------------")


# -------- Level 2 --------
# TODO: Create a function to search books by author OR genre
# Search should be case-insensitive
# Return a list of matching books
#def find_book(books: list[dict]):
def search_book():
    user_search = input("Hi to search for a book please enter either an Author or a Genre:\n")
    found_titles = [] #stores the user input into a list
    for books in library_books:
        author = books["author"].lower() #makes the author search case insensitive
        genre = books["genre"].lower() #makes the genre search case insensitive
        if user_search.lower().strip() in author or user_search.lower().strip() in genre: #.lower and .strip for just in case the user enters unwantd capitalization or unwanted spaces
            found_titles.append(books["title"])
    if found_titles:
        print("--------------------------------")
        print(f"{len(found_titles)} found:") #names the amount of books found based on the users input
        for title in found_titles:
            print(f"{title}")
        print("--------------------------------") #outside the for loop
    else:
        print(f"\nbooks not found for {user_search}") #edge case if the user enters a genre or author that isn't in the library
    

# -------- Level 3 --------
# TODO: Create a function to checkout a book by ID
# If the book is available:
#   - Mark it unavailable
#   - Set the due_date to 2 weeks from today
#   - Increment the checkouts counter
# If it is not available:
#   - Print a message saying it's already checked out


# -------- Level 4 --------
# TODO: Create a function to return a book by ID
# Set its availability to True and clear the due_date

# TODO: Create a function to list all overdue books
# A book is overdue if its due_date is before today AND it is still checked out


# -------- Level 5 --------
# TODO: Convert your data into a Book class with methods like checkout() and return_book()
# TODO: Add a simple menu that allows the user to choose different options like view, search, checkout, return, etc.

# -------- Optional Advanced Features --------
# You can implement these to move into Tier 4:
# - Add a new book (via input) to the catalog
# - Sort and display the top 3 most checked-out books
# - Partial title/author search
# - Save/load catalog to file (CSV or JSON)
# - Anything else you want to build on top of the system!

if __name__ == "__main__":
    # You can use this space to test your functions
    pass
view_books()
search_book()