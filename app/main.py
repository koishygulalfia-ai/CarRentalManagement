import logging
from datetime import date

from app.models import Car, Rental

from app.storage import (
    load_cars,
    load_rentals,
    save_cars,
    save_rentals
)


# Журнал жүргізу
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s",
    encoding="utf-8"
)


# Мәліметтерді жүктеу
cars = load_cars()
rentals = load_rentals()


# 1. Автокөлік қосу
def add_car():

    try:
        car_id = max(
            (car.car_id for car in cars),
            default=0
        ) + 1

        brand = input("Автокөлік маркасы: ").strip()
        model = input("Автокөлік моделі: ").strip()
        year = int(input("Шыққан жылы: "))
        daily_rate = float(input("Бір күндік бағасы: "))

        if not brand or not model:
            print("Марка мен модель бос болмауы керек!")
            return

        if year < 1900 or daily_rate <= 0:
            print("Мәліметтер дұрыс енгізілмеді!")
            return

        car = Car(
            car_id,
            brand,
            model,
            year,
            daily_rate
        )

        cars.append(car)

        save_cars(cars)

        logging.info("Car %s added", car_id)

        print("Автокөлік сәтті қосылды!")

    except ValueError:
        print("Қате! Жыл мен бағаны санмен енгізіңіз.")


# 2. Барлық автокөліктерді көрсету
def show_cars(available_only=False):

    result = [
        car for car in cars
        if car.available or not available_only
    ]

    if not result:
        print("Автокөліктер тізімі бос!")
        return

    for car in result:
        print(car.display())


# 3. Автокөлікті ID бойынша іздеу
def search_car():

    try:
        car_id = int(input("Автокөлік ID енгізіңіз: "))

    except ValueError:
        print("ID сан болуы керек!")
        return

    for car in cars:

        if car.car_id == car_id:
            print(car.display())
            return

    print(f"ID {car_id} бойынша автокөлік табылмады!")


# 4. Автокөлікті жалға беру
def rent_car():

    try:
        car_id = int(input("Жалға алынатын көлік ID: "))
        days = int(input("Жалға алу күндерінің саны: "))

    except ValueError:
        print("ID және күн саны бүтін сан болуы керек!")
        return

    car = next(
        (item for item in cars if item.car_id == car_id),
        None
    )

    if car is None:
        print("Автокөлік табылмады!")
        return

    if not car.available:
        print("Бұл автокөлік қазір қолжетімді емес!")
        return

    customer = input("Клиенттің аты-жөні: ").strip()

    payment = input(
        "Төлем түрі (қолма-қол/карта): "
    ).strip().lower()

    if days <= 0:
        print("Күн саны 0-ден үлкен болуы керек!")
        return

    if not customer:
        print("Клиенттің аты-жөнін енгізіңіз!")
        return

    if payment not in ("қолма-қол", "карта"):
        print("Төлем түрі дұрыс емес!")
        return

    rental_id = max(
        (item.rental_id for item in rentals),
        default=0
    ) + 1

    total = car.daily_rate * days

    rental = Rental(
        rental_id,
        car_id,
        customer,
        days,
        total,
        payment,
        date.today().isoformat()
    )

    rentals.append(rental)

    car.available = False

    save_cars(cars)
    save_rentals(rentals)

    logging.info(
        "Rental %s created for car %s",
        rental_id,
        car_id
    )

    print("Автокөлік жалға берілді!")
    print(f"Жалпы төлем: {total:.2f} тг")


# 5. Автокөлікті қайтару
def return_car():

    try:
        car_id = int(input("Қайтарылатын көлік ID: "))

    except ValueError:
        print("ID сан болуы керек!")
        return

    rental = next(
        (
            item for item in reversed(rentals)
            if item.car_id == car_id and not item.returned
        ),
        None
    )

    car = next(
        (item for item in cars if item.car_id == car_id),
        None
    )

    if rental is None or car is None:
        print("Белсенді жалға беру жазбасы табылмады!")
        return

    rental.returned = True
    car.available = True

    save_cars(cars)
    save_rentals(rentals)

    logging.info("Car %s returned", car_id)

    print("Автокөлік сәтті қайтарылды!")


# 6. Қолжетімді автокөліктерді көрсету
def show_available_cars():

    print("\n===== ҚОЛЖЕТІМДІ АВТОКӨЛІКТЕР =====")

    show_cars(available_only=True)


# 7. Жалға беру тарихын көрсету
def show_rentals():

    if not rentals:
        print("Жалға беру тарихы бос!")
        return

    print("\n===== ЖАЛҒА БЕРУ ТАРИХЫ =====")

    for rental in rentals:
        print(rental.display())


# 8. Жалға беру статистикасы
def rental_statistics():

    if not rentals:
        print("Статистика үшін мәлімет жоқ!")
        return

    total_income = sum(
        item.total_price for item in rentals
    )

    active = sum(
        not item.returned for item in rentals
    )

    print("\n===== СТАТИСТИКА =====")

    print(f"Жалға беру саны: {len(rentals)}")

    print(f"Белсенді жалға берулер: {active}")

    print(f"Жалпы есептелген табыс: {total_income:.2f} тг")


# 9. Орташа жалға беру құнын есептеу
def calculate_average_rental():

    if not rentals:
        print("Статистика үшін мәлімет жоқ!")
        return

    average = sum(
        item.total_price for item in rentals
    ) / len(rentals)

    print(f"Орташа жалға беру құны: {average:.2f} тг")


# 10. Автокөліктер санын есептеу
def count_cars():

    print(f"Автокөліктердің жалпы саны: {len(cars)}")

# 11. Қазір жалға берілген автокөліктер санын есептеу
def count_rented_cars():

    rented = sum(
        not car.available for car in cars
    )

    print(f"Қазір жалға берілген автокөліктер саны: {rented}")

# Негізгі мәзір
def menu():

    while True:

        print("\n====================================")
        print("     CAR RENTAL MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Автокөлік қосу")
        print("2. Барлық автокөліктерді көрсету")
        print("3. Автокөлікті ID бойынша іздеу")
        print("4. Автокөлікті жалға беру")
        print("5. Автокөлікті қайтару")
        print("6. Қолжетімді автокөліктер")
        print("7. Жалға беру тарихы")
        print("8. Жалға беру статистикасы")
        print("9. Орташа жалға беру құнын есептеу")
        print("10. Автокөліктер санын есептеу")
        print("11. Жалға берілген автокөліктер санын есептеу")
        print("0. Бағдарламадан шығу")

        choice = input("\nТаңдауыңыз: ").strip()

        actions = {
    "1": add_car,
    "2": show_cars,
    "3": search_car,
    "4": rent_car,
    "5": return_car,
    "6": show_available_cars,
    "7": show_rentals,
    "8": rental_statistics,
    "9": calculate_average_rental,
    "10": count_cars,
    "11": count_rented_cars
}

        if choice == "0":

            print("Бағдарлама аяқталды!")
            break

        action = actions.get(choice)

        if action:
            action()

        else:
            print("Қате таңдау! Қайта енгізіңіз.")


# Бағдарламаны іске қосу
if __name__ == "__main__":
    menu()
    