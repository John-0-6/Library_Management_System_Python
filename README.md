# Library Management System (Python)

A **console-based Library Management System** built in **Python**.  
This system allows managing books, borrowing and returning books, and saving/loading data using JSON files for persistence.

---

## Features

- Add new **Books** (title and author)  
- Display all available **Books**  
- Borrow books with availability tracking  
- Return borrowed books  
- Persistent storage using **JSON file (`data.json`)** ✅  
- Auto-loads saved books when program starts  
- Input validation for invalid menu choices and missing books  

---

## OOP Concepts Used

- Classes & Objects (`Book`, `Library`)  
- Encapsulation (book state managed inside class)  
- Class methods (`from_dict`) for rebuilding objects from JSON  
- Methods handling behavior (`borrow_book`, `return_book`)  
- Separation of concerns:
  - `Book` → data model  
  - `Library` → system logic  
  - `main` → user interface  
- Collections: `list` for storing books  
- File handling using `json` module for persistence  

---

## Technologies Used

- Python 3  
- Built-in `json` module  
- Console input/output (`input`, `print`)  
- File handling (`open`, `read`, `write`)  
- Object-Oriented Programming (OOP)  

---

## How It Works

1. The program loads existing book data from `data.json` (if available).  
2. The main menu provides options:  
   - Add Book  
   - Display Books  
   - Borrow Book  
   - Return Book  
   - Save Data  
   - Exit Program  

3. Each book has:
   - Title  
   - Author  
   - Availability status (`Available` / `Borrowed`)  

4. Borrowing a book marks it as unavailable.  
5. Returning a book restores its availability.  
6. All changes can be saved to a JSON file for persistence.  

---

## Usage

### Clone the repository
```bash
  git clone https://github.com/John-0-6/Library-Management-System-Python.git
  cd library-management-system
