from myprint import print

class Library:
    def issue_book(self, book, user):
        with open("library.txt", "a") as f:
            f.write(book + " issued to " + user + "\n")

    def return_book(self, book, user):
        with open("library.txt", "a") as f:
            f.write(book + " returned by " + user + "\n")

lib = Library()

while True:
    choice = input("enter issue return view or exit: ")

    if choice == "issue":
        book = input("enter book name: ")
        user = input("enter user name: ")
        lib.issue_book(book, user)
        print("book issued")

    elif choice == "return":
        book = input("enter book name: ")
        user = input("enter user name: ")
        lib.return_book(book, user)
        print("book returned")

    elif choice == "view":
        with open("library.txt", "r") as f:
            print(f.read())

    elif choice == "exit":
        break

    else:
        print("invalid choice")
