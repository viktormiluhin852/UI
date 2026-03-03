"""Генерация тестовых данных для UI-тестов."""

from random import choice, randint, sample
import string

import allure


class DataGenerator:
    """Генератор случайных email, имён и паролей для тестов регистрации и логина."""

    @staticmethod
    @allure.step("Сгенерировать случайный email")
    def generate_random_email() -> str:
        """Возвращает случайный email вида test_<число>@email.qa."""
        return f"test_{randint(10000, 99999)}@email.qa"

    @staticmethod
    @allure.step("Сгенерировать случайное имя")
    def generate_random_name() -> str:
        """Возвращает случайное имя из фиксированного списка (Иван, Мария, Алексей, Елена, Дмитрий)."""
        names = ["Иван", "Мария", "Алексей", "Елена", "Дмитрий"]
        return choice(names)

    @staticmethod
    @allure.step("Сгенерировать случайный пароль")
    def generate_random_password() -> str:
        """Пароль 8–32 символа: латиница, минимум одна заглавная, одна строчная, одна цифра, без пробелов."""
        length = randint(10, 16)
        rest = length - 3
        chars = string.ascii_letters + string.digits
        part = "".join(choice(chars) for _ in range(rest))
        required = [choice(string.ascii_uppercase), choice(string.ascii_lowercase), choice(string.digits)]
        return "".join(sample(required + list(part), len(required) + rest))
