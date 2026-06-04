from library import Library
from book import Book


file_name = "data.json"


def menu():
    print()
    print("=-=-=-Library Management-=-=-=")
    print("""1. Add Book
2. Displays Books
3. Borrow Book
4. Return Book
5. Save
6. Exit""")


def main():

    library = Library()
    library.load_data(file_name)


    while True:

        menu()

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                title = input("Book Title: ").capitalize()
                author = input("Author: ").capitalize()

                library.add_book(title, author)

            case 2:
                library.display_books()

            case 3:
                title = input("Book Title: ").capitalize()

                library.borrow_book(title)

            case 4:
                title = input("Book Title: ").capitalize()

                library.return_book(title)

            case 5:
                pass

            case 6:
                print("=-=-=-Exiting Program-=-=-=")
                break


if __name__ == "__main__":
    main()
