from dataclasses import dataclass


@dataclass
class Car:
    car_id: int
    brand: str
    model: str
    year: int
    daily_rate: float
    available: bool = True

    def display(self):
        status = "Қолжетімді" if self.available else "Жалға берілген"

        return (
            f"ID: {self.car_id} | "
            f"Маркасы: {self.brand} | "
            f"Моделі: {self.model} | "
            f"Жылы: {self.year} | "
            f"Бағасы: {self.daily_rate} тг/күн | "
            f"Статусы: {status}"
        )


@dataclass
class Rental:
    rental_id: int
    car_id: int
    customer_name: str
    days: int
    total_price: float
    payment_method: str
    rental_date: str
    returned: bool = False

    def display(self):
        status = "Қайтарылды" if self.returned else "Белсенді"

        return (
            f"Жалдау ID: {self.rental_id} | "
            f"Көлік ID: {self.car_id} | "
            f"Клиент: {self.customer_name} | "
            f"Күн саны: {self.days} | "
            f"Жалпы төлем: {self.total_price} тг | "
            f"Төлем түрі: {self.payment_method} | "
            f"Статусы: {status}"
        )
        