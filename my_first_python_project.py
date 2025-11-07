class menu:
    def show_main_menu(self):
        while True:
            choice = int(input("1.members\n2.books\n3.quit\nenter your choice: "))
            if choice not in [1,2]:
                print("enter a valid choice")
                print('=' * 40)
                break
            break
        return choice
    
    def show_book_menu(self):
        while True:
            try:
                choice = int(input("1.add book\n2.delete book\n3.edit book info\n4.search book\n5.show all books\n6.quit\nenter your choice: "))
                if choice in [1,2,3,4,5,6]:
                    return choice
                else:
                    print("enter a valid choice")
                    print('=' * 40)
            except ValueError:
                print("invalid input please enter a number")
    
    def show_members_menu(self):
        while True:
            choice = int(input("1.add member\n2.delete member\n3.show member info\n4.quit\nenter your choice: "))
            if choice not in [1,2,3,4]:
                print("enter a valid choice")
                print('=' * 40)
            break
class book:
    def __init__(self):
        self.library_books = {}
        self.is_borrowed = False

    def add_book(self):
        name = input("enter the book name: ")
        while True:
            price = input("enter the price of the book: ")
            if price.isdigit():
                self.library_books[name] = float(price)
                break
            else:
                print("invalid price please enter a number")
                print(40*'=')

    def edit_book_info(self):
        while True:
            choice = input("what is the book do you want to edit: ")
            if choice in self.library_books:
                choice2 = int(input("what do you want to edit\n1.name\n2.price\nenter your choice: "))
                if choice2 == 1:
                    new_name = input("enter the new name of the book: ")
                    self.library_books[new_name] = self.library_books.pop(choice)
                    print("name edited succefully")
                    break
                elif choice2 == 2:
                    new_price = int(input("enter the new price of the book: "))
                    self.library_books[choice] = new_price
                    print("price edited succefully")
                    break
                else:
                    print("enter a valid number")
                    print(40 * '=')
            else:
                print("book is not found")
                break
    
    def delete_book(self):
        while True:
            choice = input("enter the book you want to delete: ")
            if choice in self.library_books:
                self.library_books.pop(choice)
                break
            elif choice not in self.library_books:
                choice2 =  int(input("the book is not found\n1.write another name\n2.quit\nenter your choice: "))
                if choice2 == 1:
                    continue
                elif choice2 == 2:
                    break
                else:
                    print("enter a valid choice")
                    print(40*'=')
    
    def search_book(self):
        while True:
            choice = input("enter the book you want to search for: ")
            if choice in self.library_books:
                print(f"the book {choice} is found")
                break
            else:
                print(f"the book {choice} is not found")
                break
    
    def show_all_books(self):
        for name in self.library_books:
            print(f"book: {name} , price: {self.library_books[name]}")

class member:
    def __init__(self):
        
        self.borrowed_books = []
        self.members = []

    def add_member(self):
        while True:
            name = input("enter your name: ")
            while True:
                age = input("enter your age: ")
                if age.isdigit():
                    age = int(age)
                    break
                else:
                    print("enter a valid age")
                    print(40 * '=')
            gender = input("enter your gender: ")
            self.members.append({
                "name":name,
                "age" :age,
                "gender":gender
            })
            break
    
    def show_member_info(self):
        while True:
            choice = input("enter the member you wnat to know about: ")
            for i in self.members:
                if i["name"].lower() == choice.lower():
                    print(f"name: {i["name"]}")
                    print(f"age: {i["age"]}")
                    print(f"gender: {i["gender"]}")
            break
    
    def delete_member(self):
        while True:
            choice = input("enter the member you want to delete: ")
            for i in self.members:
                if i["name"].lower() == choice.lower():
                    self.members.remove(i)
                    break
                else:
                    print("member not found")
                    break
            break
class borrowed(book):
    def __init__(self):
        self.borrowed_books = {}
        super().__init__()
    def borrow_book(self):
        while True:
            choice = input("enter the book you wnat to borrow: ")
            if choice in self.library_books:
                if self.is_borrowed[choice] == False:
                    self.is_borrowed[choice] = True
                    break
            else:
                print("the book is borrowed")
            break
class program:
    def __init__(self):
        self.members = member()
        self.books = book()
        self.borrow = borrowed()
        self.menu = menu()

    def start_program(self):
        while True:
            choice = self.menu.show_main_menu()
            if choice == 1:
                member_choice = self.menu.show_members_menu()
                if member_choice == 1:
                    self.members.add_member()
        
                elif member_choice == 2:
                    self.members.delete_member()
                    
                elif member_choice == 3:
                    self.members.show_member_info()
                
                elif member_choice == 4:
                    continue
                
                else:
                    print("enter a valid choice")   
            if choice == 2:
                book_choice = self.menu.show_book_menu()
                if book_choice == 1:
                    self.books.add_book()

                elif book_choice == 2:
                    self.books.delete_book()

                elif book_choice == 3:
                    self.books.edit_book_info()

                elif book_choice == 4:
                    self.books.search_book()

                elif book_choice == 5:
                       continue                 
                else:
                    print("enter a valid choice")
            
            if choice == 3:
                print("thanks for coming see you later")
                break