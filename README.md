# 🐍 Python OOP Practice Exercises

A beginner-friendly collection of **5 hands-on Python exercises** focused on the core pillars of Object-Oriented Programming -
**Class, Object, Constructor, and Destructor.**

Each exercise uses a real-world scenario to make the concepts easy to understand and remember.

## 📁 Project Structure

```
python-oop-practice/
│
└── 📄 main.py          # All 5 exercises in a single file
```

---

## 🧩 Exercises

---

### Exercise 1 — Student

**Scenario:** Model a student with a name. Print a message when the student object is created and when it is deleted.

**Tasks:**
- Create a `Student` class with a `name` attribute
- Create **3 student objects** with different names
- Use `__init__` and `__del__` to print lifecycle messages

```python
class Student:
    def __init__(self, name):
        self.name = name
        print(f"Student {self.name} has been created.")

    def __del__(self):
        print(f"Student {self.name} has been deleted.")

student1 = Student("Waffy")
student2 = Student("Illin")
student3 = Student("Sidrat")
```

**What you will learn:**
- How to define a class with a single attribute
- How the constructor is triggered at object creation
- How the destructor is triggered when the program ends

---

### Exercise 2 — Car

**Scenario:** Represent a car using its brand and model. Track when each car object is created and destroyed.

**Tasks:**
- Create a `Car` class with `brand` and `model` attributes
- Create **2 car objects** with different brands and models
- Display messages on creation and destruction

```python
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        print(f"Car {self.brand} {self.model} Object created.")

    def __del__(self):
        print(f"Car {self.brand} {self.model} Object Destroyed")

car1 = Car("Genesis", "G70")
car2 = Car("Audi", "Fastback")
```

**What you will learn:**
- How to work with multiple attributes inside a class
- How two separate objects hold independent data
- How the destructor cleans up each object

---

### Exercise 3 — Book

**Scenario:** Represent a library book with a title and author. Log when the book is added to or removed from the system.

**Tasks:**
- Create a `Book` class with `title` and `author` attributes
- Create **2 book objects** with real book titles and authors
- Use constructor and destructor to display messages

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        print(f"Book '{self.title}' by {self.author} added.")

    def __del__(self):
        print(f"Book '{self.title}' by {self.author} removed.")

book1 = Book("Python", "Tamim Shahriar")
book2 = Book("Artificial Intelligence", "Rokibul Hasan")
```

**What you will learn:**
- How to model real-world entities using classes
- How string attributes are stored and displayed
- How constructor and destructor messages track object lifecycle

---

### Exercise 4 — Account

**Scenario:** Simulate a basic bank account with an account number and balance. Log when each account is opened and closed.

**Tasks:**
- Create an `Account` class with `account_number` and `balance` attributes
- Create **2 account objects** with different balances
- Display messages when accounts are created and destroyed

```python
class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
        print(f"Account {self.account_number} created with balance: {self.balance}.")

    def __del__(self):
        print(f"Account {self.account_number} has been deleted.")

account1 = Account(123456789012, 500)
account2 = Account(987654321098, 1000)
```

**What you will learn:**
- How to store numeric data (integers) as object attributes
- How constructors can receive and display multiple data types
- How object destruction is logged automatically

---

### Exercise 5 — Mobile

**Scenario:** Represent a smartphone with a brand name and price. Track each device from the moment it is created to when it is removed.

**Tasks:**
- Create a `Mobile` class with `brand` and `price` attributes
- Create **2 mobile objects** with different brands and prices
- Use constructor and destructor to display messages

```python
class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
        print(f"Mobile '{self.brand}' priced at {self.price} BDT created.")

    def __del__(self):
        print(f"Mobile '{self.brand}' priced at {self.price} BDT destroyed.")

mobile1 = Mobile("Motorola Edge 50 Pro", 42000)
mobile2 = Mobile("Samsung Galaxy A36 5G", 40000)
```

**What you will learn:**
- How to combine string and numeric attributes in one class
- How to represent product data using OOP
- How destructors confirm object removal

---

## ▶️ How to Run

### Step 1 — Clone the repository

```bash
git clone https://github.com/WaffySharmin/python-OOP-practice-exercises.git
cd python-oop-practice
```

### Step 2 — Run the file

```bash
# Windows
python main.py

# macOS / Linux
python3 main.py
```

> ✅ No external libraries required. This project uses only built-in Python features.

---

## 📤 Expected Output

When you run `main.py`, you should see the following output:

```
Student Waffy has been created.
Student Illin has been created.
Student Sidrat has been created.

Car Genesis G70 Object created.
Car Audi Fastback Object created.

Book 'Python' by Tamim Shahriar added.
Book 'Artificial Intelligence' by Rokibul Hasan added.

Account 123456789012 created with balance: 500.
Account 987654321098 created with balance: 1000.

Mobile 'Motorola Edge 50 Pro' priced at 42000 BDT created.
Mobile 'Samsung Galaxy A36 5G' priced at 40000 BDT created.

------------ Program Ends — Destructor Calls Begin ------------

Mobile 'Samsung Galaxy A36 5G' priced at 40000 BDT destroyed.
Mobile 'Motorola Edge 50 Pro' priced at 42000 BDT destroyed.
Account 987654321098 has been deleted.
Account 123456789012 has been deleted.
Book 'Artificial Intelligence' by Rokibul Hasan removed.
Book 'Python' by Tamim Shahriar removed.
Car Audi Fastback Object Destroyed
Car Genesis G70 Object Destroyed
Student Sidrat has been deleted.
Student Illin has been deleted.
Student Waffy has been deleted.
```

> 💡 **Why does the destructor run in reverse order?**
> Python's garbage collector destroys objects in **LIFO (Last In, First Out)** order — the last object created is the first one to be destroyed. This is standard Python behavior and not a bug.

---

## 📖 Concept Deep Dive

### What is a Class?

A **class** is a blueprint that defines what attributes and behaviors an object will have. Think of it like a cookie cutter — the class is the cutter, and the objects are the cookies.

```python
class Student:      # This is the class (blueprint)
    pass
```

---

### What is an Object?

An **object** is a real instance created from a class. Each object has its own copy of the attributes defined in the class.

```python
student1 = Student("Waffy")    # Object 1
student2 = Student("Illin")    # Object 2 — completely independent
```

---

### What is a Constructor?

The **constructor** is the `__init__` method. It runs automatically the moment an object is created. It is used to set up the initial data for the object.

```python
def __init__(self, name):
    self.name = name              # Store the name for this object
    print(f"{self.name} created") # Confirm creation
```

---

### What is a Destructor?

The **destructor** is the `__del__` method. It runs automatically when the object is about to be deleted — either by `del obj` or when the program ends.

```python
def __del__(self):
    print(f"{self.name} deleted")  # Confirm destruction
```

---

### Object Lifecycle at a Glance

```
obj = ClassName()          Object is created       __init__ runs
        ↓
   Object exists           Data is accessible      obj.name, obj.price ...
        ↓
del obj / program ends     Object is destroyed     __del__ runs
```

---


*Made with ❤️ for Python beginners*

</div>

