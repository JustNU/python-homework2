print("Starting Task 1")
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount >= 1:
            self.__balance += amount
            print(f"Deposit successful! (Current balance: {self.__balance})")
        else:
            print(f"Deposit amount must be a positive value! (Deposit amount was {amount})")

    def withdraw(self, amount):
        if amount < 0:
            amount = amount * -1

        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdraw successful! (Current balance: {self.__balance})")
        else:
            print(f"Cannot withdraw amount higher than balance! (Withdraw amount {amount})")

    def display_info(self):
        print(f"Current balance: {self.__balance}")

class SavingsAccount(BankAccount):
    def __init__(self, balance, interest_rate):
        super().__init__(balance)
        self.__interest_rate = interest_rate

    @property
    def interest_rate(self):
        return self.__interest_rate

    def display_info(self):
        super().display_info()
        print(f"Interest rate: {self.__interest_rate}")

account1 = BankAccount(1000)
account1.display_info()

account2 = SavingsAccount(1000, 0.01)
account2.display_info()
print("Finished Task 1\n")

print("Starting Task 2")
class Course:
    def __init__(self, title, duration):
        self.__title = title
        self.__duration = duration

    @property
    def title(self):
        return self.__title

    @property
    def duration(self):
        return self.__duration

    def get_info(self):
        print(f"Course Title: {self.__title}")
        print(f"Course Duration: {self.__duration} hours")

class PremiumCourse(Course):
    def __init__(self, title, duration, mentor):
        super().__init__(title, duration)
        self.__mentor = mentor

    @property
    def mentor(self):
        return self.__mentor

    def get_info(self):
        super().get_info()
        print(f"Course Mentor: {self.__mentor}")

course1 = PremiumCourse("Course Name", 12, "Course Mentor")
course1.get_info()
print("Finished Task 2\n")

print("Starting Task 3")
class Animal:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    def make_sound(self):
        print("Some sound")

    def display_info(self):
        print(f"Name: {self.__name}")

class Pet(Animal):
    def __init__(self, name, owner):
        super().__init__(name)
        self.__owner = owner

    @property
    def owner(self):
        return self.__owner

    def make_sound(self):
        print(f"{self.name} makes a cute sound")

    def display_info(self):
        super().display_info()
        print(f"Owner: {self.__owner}")

pet1 = Pet("Pet", "Owner")
pet1.make_sound()
pet1.display_info()
print("Finished Task 3\n")

print("Starting Task 4")
class Rectangle:
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    @property
    def width(self):
        return self.__width

    @property
    def height(self):
        return self.__height

    @property
    def area(self):
        return self.__width * self.__height

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    @property
    def side(self):
        return self.width

square1 = Square(5)
print(square1.area)
print(square1.side)
print("Finished Task 4\n")

print("Starting Task 5")
class User:
    def __init__(self, username, email):
        self.__username = username
        self.__email = email

    @property
    def username(self):
        return self.__username

    @property
    def email(self):
        return self.__email

    def display_info(self):
        print(f"Username: {self.__username}")
        print(f"Email: {self.__email}")

class Admin(User):
    def __init__(self, username, email, admin_level):
        super().__init__(username, email)
        if 1 <= admin_level <= 3:
            self.__admin_level = admin_level
        else:
            raise ValueError("Admin Level must be between 1 and 3")

    @property
    def admin_level(self):
        return self.__admin_level

    def display_info(self):
        super().display_info()
        print(f"Admin Level: {self.__admin_level}")

# this will throw an error, as it should
#admin1 = Admin("Admin", "admin@admin.com", 4)
admin2 = Admin("Admin 2", "admin2@admin2.com", 3)
admin2.display_info()
print("Finished Task 5\n")