#Exercise 3: Book Class
#1. Create a Book class with title and author
#2. Create two book objects.
#3. Use the consturctor and destructor to display messages.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        print(f"Book {self.title} {self.author}  added.")
        
    def __del__(self):
        print(f"Book {self.title} {self.author}  removed.")

book1 = Book("Python" , "Tamim Shahriar")
book2 = Book("Artificial Intelligence" , "Rokibul Hasan")
