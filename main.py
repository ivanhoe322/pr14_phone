class Phone:
    def __init__(
        self,
        brand: str,
        model: str,
        price: float,
        color: str,
        storage_gb: int,
        is_in_stock: bool
    ) -> None:
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        self.price *= (1 - discount_percent / 100)

    def check_availability(self) -> str:
        if self.is_in_stock:
            return "В наличии"
        else:
            return "Нет в наличии"

    def __str__(self) -> str:
        return (
            f"{self.brand} {self.model} | "
            f"{self.storage_gb}GB | "
            f"{self.color} | "
            f"{self.price:.2f} руб | "
            f"{self.check_availability()}"
        )


# Создание объектов
phone1 = Phone("Apple", "iPhone 15", 120000.0, "Black", 256, True)
phone2 = Phone("Samsung", "Galaxy S24", 95000.0, "White", 128, True)
phone3 = Phone("Xiaomi", "Redmi Note 13", 35000.0, "Blue", 256, False)
phone4 = Phone("Google", "Pixel 8", 88000.0, "Gray", 128, True)

# Демонстрация методов
print(phone1.get_full_name())

phone1.apply_discount(10)
print("После скидки:", phone1.price)

print(phone3.check_availability())

print(phone1)
print(phone2)
print(phone3)
print(phone4)