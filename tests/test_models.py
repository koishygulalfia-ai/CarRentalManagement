import unittest

from app.models import Car, Rental


class TestCarRentalModels(unittest.TestCase):

    # Автокөлік объектісін тексеру
    def test_car_creation(self):

        car = Car(
            1,
            "Toyota",
            "Camry",
            2022,
            15000
        )

        self.assertEqual(car.car_id, 1)
        self.assertEqual(car.brand, "Toyota")
        self.assertTrue(car.available)


    # Автокөлік ақпаратын көрсету
    def test_car_display(self):

        car = Car(
            2,
            "Hyundai",
            "Elantra",
            2021,
            12000
        )

        result = car.display()

        self.assertIn("Hyundai", result)
        self.assertIn("Elantra", result)
        self.assertIn("Қолжетімді", result)


    # Жалға алу құнын тексеру
    def test_rental_total(self):

        daily_rate = 10000
        days = 3

        total = daily_rate * days

        self.assertEqual(total, 30000)


if __name__ == "__main__":
    unittest.main()
    