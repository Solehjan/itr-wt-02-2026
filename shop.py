"""Domain model of an online store."""


class Product:
    """Base product sold in the online store."""

    def __init__(self, title: str, price: float, sku: str) -> None:
        self._title = title
        self._sku = sku
        self._price = 0.0
        self.price = price
        self._reviews: list[Review] = []

    @property
    def title(self) -> str:
        return self._title

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Product price must be greater than zero")
        self._price = float(value)

    @property
    def reviews(self) -> list["Review"]:
        return list(self._reviews)

    def add_review(self, review: "Review") -> None:
        if not isinstance(review, Review):
            raise TypeError("Expected a Review instance")
        self._reviews.append(review)

    def remove_review(self, review: "Review") -> None:
        if review in self._reviews:
            self._reviews.remove(review)

    def average_rating(self) -> float:
        if not self._reviews:
            return 0.0
        return round(sum(r.rating for r in self._reviews) / len(self._reviews), 2)

    def delivery_cost(self) -> float:
        return 300.0


class DigitalProduct(Product):
    """Digital product that differs from Product by instant download and zero delivery cost."""

    def __init__(self, title: str, price: float, sku: str, download_url: str) -> None:
        super().__init__(title, price, sku)
        self._download_url = download_url

    @property
    def download_url(self) -> str:
        return self._download_url

    def delivery_cost(self) -> float:
        return 0.0


class HeavyProduct(Product):
    """Bulky product that differs from Product by weight-based delivery pricing."""

    def __init__(self, title: str, price: float, sku: str, weight_kg: float) -> None:
        super().__init__(title, price, sku)
        if weight_kg <= 0:
            raise ValueError("Weight must be greater than zero")
        self._weight_kg = float(weight_kg)

    @property
    def weight_kg(self) -> float:
        return self._weight_kg

    def delivery_cost(self) -> float:
        return 300.0 + self._weight_kg * 50.0


class User:
    """Registered customer of the online store."""

    def __init__(self, name: str, email: str) -> None:
        self._name = name
        self._email = ""
        self.email = email

    @property
    def name(self) -> str:
        return self._name

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        self._email = value


class Admin(User):
    """Store administrator that differs from User by the ability to moderate and delete reviews."""

    def __init__(self, name: str, email: str, level: int = 1) -> None:
        super().__init__(name, email)
        self._level = level

    def delete_review(self, product: Product, review: "Review") -> None:
        product.remove_review(review)


class Review:
    """Customer review with a 1..5 rating attached to a specific product."""

    def __init__(self, author: User, product: Product, rating: int, text: str) -> None:
        self._author = author
        self._product = product
        self._rating = 1
        self.rating = rating
        self._text = text

    @property
    def author(self) -> User:
        return self._author

    @property
    def product(self) -> Product:
        return self._product

    @property
    def rating(self) -> int:
        return self._rating

    @rating.setter
    def rating(self, value: int) -> None:
        if not (1 <= value <= 5):
            raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    @property
    def text(self) -> str:
        return self._text

    def is_positive(self) -> bool:
        return self._rating >= 4


class Cart:
    """Shopping cart holding products chosen by a user."""

    def __init__(self, owner: User) -> None:
        self._owner = owner
        self._items: list[Product] = []

    def add(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError("Only Product instances can be added to Cart")
        self._items.append(product)

    def remove(self, product: Product) -> None:
        if product in self._items:
            self._items.remove(product)

    def total(self) -> float:
        return sum(item.price for item in self._items)

    def total_delivery(self) -> float:
        return sum(item.delivery_cost() for item in self._items)

    def count(self) -> int:
        return len(self._items)


class FeedbackForm:
    """Contact form submitted by a visitor to store support."""

    def __init__(self, email: str, subject: str, message: str) -> None:
        self._email = ""
        self.email = email
        self._subject = subject
        self._message = message
        self._sent = False

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        self._email = value

    @property
    def is_sent(self) -> bool:
        return self._sent

    def send(self) -> str:
        if not self._message.strip():
            raise ValueError("Feedback message cannot be empty")
        self._sent = True
        return f"Feedback '{self._subject}' from {self._email} has been sent"


if __name__ == "__main__":
    anna = User("Anna", "anna@example.com")
    admin = Admin("Igor", "admin@example.com", level=2)

    mug = Product("Ceramic Mug", 450, "MUG-01")
    ebook = DigitalProduct("Python Guide", 990, "EBOOK-01", "https://shop.local/dl/python")
    desk = HeavyProduct("Standing Desk", 18500, "DESK-01", weight_kg=24)

    cart = Cart(anna)
    for item in (mug, ebook, desk):
        cart.add(item)
        print(f"{item.title}: price={item.price}, delivery={item.delivery_cost()}")

    print(f"Cart items: {cart.count()}, goods total: {cart.total()}, delivery total: {cart.total_delivery()}")

    r1 = Review(anna, mug, 5, "Great mug!")
    r2 = Review(anna, mug, 2, "Arrived a bit late")
    mug.add_review(r1)
    mug.add_review(r2)
    print(f"Reviews before moderation: {len(mug.reviews)}, avg={mug.average_rating()}, r1 positive={r1.is_positive()}")
    admin.delete_review(mug, r2)
    print(f"Reviews after admin delete: {len(mug.reviews)}, avg={mug.average_rating()}")

    form = FeedbackForm(anna.email, "Delivery question", "When will my desk arrive?")
    print(form.send(), "| is_sent:", form.is_sent)
