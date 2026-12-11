import logging
from datetime import date
from app.models import Car, Rental
from app.storage import load_cars, load_rentals, save_cars, save_rentals

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s",
    encoding="utf-8"
)

cars = load_cars()
rentals = load_rentals()


# 1. Автокөліктерді қосу, көрсету және іздеу
def manage_cars():
    print("\n1. Қосу\n2. Барлығын көрсету\n3. ID бойынша іздеу")
    choice = input("Таңдаңыз: ")

    if choice == "1":
        try:
            car_id = max((c.car_id for c in cars), default=0) + 1
            brand = input("Маркасы: ").strip()
            model = input("Моделі: ").strip()
            year = int(input("Шыққан жылы: "))
            price = float(input("Күндік бағасы: "))

            if not brand or not model or year < 1900 or price <= 0:
                print("Мәліметтер дұрыс емес!")
                return

            cars.append(Car(car_id, brand, model, year, price))
            save_cars(cars)
            logging.info("Car %s added", car_id)
            print("Автокөлік қосылды!")

        except ValueError:
            print("Қате! Сандарды дұрыс енгізіңіз.")

    elif choice == "2":
        for car in cars:
            print(car.display())

    elif choice == "3":
        try:
            car_id = int(input("Автокөлік ID: "))
            car = next((c for c in cars if c.car_id == car_id), None)
            print(car.display() if car else "Автокөлік табылмады!")
        except ValueError:
            print("ID сан болуы керек!")


# 2. Автокөлікті жалға беру
def rent_car():
    try:
        car_id = int(input("Автокөлік ID: "))
        days = int(input("Күн саны: "))

        car = next((c for c in cars if c.car_id == car_id), None)

        if not car or not car.available or days <= 0:
            print("Автокөлік қолжетімсіз немесе мәлімет қате!")
            return

        customer = input("Клиенттің аты-жөні: ").strip()
        payment = input("Төлем түрі (қолма-қол/карта): ").strip().lower()

        if not customer or payment not in ("қолма-қол", "карта"):
            print("Клиент немесе төлем мәліметі қате!")
            return

        rental_id = max((r.rental_id for r in rentals), default=0) + 1
        total = car.daily_rate * days

        rental = Rental(
            rental_id, car_id, customer, days, total,
            payment, date.today().isoformat()
        )

        rentals.append(rental)
        car.available = False
        save_cars(cars)
        save_rentals(rentals)

        logging.info("Rental %s created", rental_id)
        print(f"Жалға берілді! Жалпы төлем: {total:.2f} тг")

    except ValueError:
        print("ID және күн санын дұрыс енгізіңіз!")


# 3. Автокөлікті қайтару
def return_car():
    try:
        car_id = int(input("Қайтарылатын көлік ID: "))
        car = next((c for c in cars if c.car_id == car_id), None)
        rental = next(
            (r for r in reversed(rentals)
             if r.car_id == car_id and not r.returned),
            None
        )

        if not car or not rental:
            print("Белсенді жалға беру табылмады!")
            return

        car.available = True
        rental.returned = True
        save_cars(cars)
        save_rentals(rentals)

        logging.info("Car %s returned", car_id)
        print("Автокөлік қайтарылды!")

    except ValueError:
        print("ID сан болуы керек!")


# 4. Жалға беру тарихы мен статистика
def show_statistics():
    print("\n===== ЖАЛҒА БЕРУ ТАРИХЫ =====")

    for rental in rentals:
        print(rental.display())

    total = sum(r.total_price for r in rentals)
    active = sum(not r.returned for r in rentals)
    rented = sum(not c.available for c in cars)

    print("\n===== СТАТИСТИКА =====")
    print(f"Автокөліктер саны: {len(cars)}")
    print(f"Жалға беру саны: {len(rentals)}")
    print(f"Белсенді жалға берулер: {active}")
    print(f"Жалға берілген көліктер: {rented}")
    print(f"Жалпы табыс: {total:.2f} тг")

    if rentals:
        print(f"Орташа төлем: {total / len(rentals):.2f} тг")


# 5. Негізгі мәзір
def menu():
    actions = {
        "1": manage_cars,
        "2": rent_car,
        "3": return_car,
        "4": show_statistics
    }

    while True:
        print("\n===== CAR RENTAL MANAGEMENT =====")
        print("1. Автокөліктерді басқару")
        print("2. Автокөлікті жалға беру")
        print("3. Автокөлікті қайтару")
        print("4. Тарих және статистика (жаңартылды)")
        print("0. Шығу")

        choice = input("Таңдауыңыз: ").strip()

        if choice == "0":
            print("Бағдарлама аяқталды!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("Қате таңдау!")


if __name__ == "__main__":
    menu()

    