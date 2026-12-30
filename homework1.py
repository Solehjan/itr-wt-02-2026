"""Additional OOP exercises for lesson 1."""


class BankAccount:
    """Bank account with non-negative balance validation."""

    def __init__(self, owner: str, balance: float = 0) -> None:
        self._owner = owner
        self._balance = 0.0
        self.balance = balance

    @property
    def owner(self) -> str:
        return self._owner

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance = self._balance + amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        self.balance = self._balance - amount


class Shape:
    """Abstract base geometric shape."""

    PI = 3.14

    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement area()")


class Circle(Shape):
    """Circle shape defined by its radius."""

    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self._radius = radius

    def area(self) -> float:
        return self.PI * self._radius ** 2


class Rectangle(Shape):
    """Rectangle shape defined by width and height."""

    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive")
        self._width = width
        self._height = height

    def area(self) -> float:
        return self._width * self._height


class Book:
    """Book with a title and an author."""

    def __init__(self, title: str, author: str) -> None:
        self._title = title
        self._author = author

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> str:
        return self._author

    def __repr__(self) -> str:
        return f"Book({self._title!r}, {self._author!r})"


class Library:
    """Library that stores a collection of Book instances."""

    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("Only Book instances can be added to Library")
        self._books.append(book)

    def find_by_author(self, author: str) -> list[Book]:
        return [book for book in self._books if book.author == author]

    def count(self) -> int:
        return len(self._books)


if __name__ == "__main__":
    # Exercise 1: BankAccount
    acc = BankAccount("Анна", 100)
    print("Initial balance:", acc.balance)
    acc.deposit(50)
    print("After deposit(50):", acc.balance)
    try:
        acc.withdraw(500)
    except ValueError as exc:
        print("withdraw(500) error:", exc)
    print("Balance unchanged:", acc.balance)

    # Exercise 2: Shape hierarchy
    for shape in (Circle(2), Rectangle(3, 4)):
        print(f"{type(shape).__name__} area:", shape.area(), "| is Shape:", isinstance(shape, Shape))

    # Exercise 3: Library & Book
    lib1 = Library()
    lib2 = Library()
    lib1.add_book(Book("Clean Code", "Robert Martin"))
    lib1.add_book(Book("Clean Architecture", "Robert Martin"))
    print("lib1 count:", lib1.count(), "| lib2 count:", lib2.count())
    print("Found by Robert Martin:", lib1.find_by_author("Robert Martin"))
    print("Found by Unknown:", lib1.find_by_author("Unknown"))
