from random import randint

import allure
import pytest
from playwright.sync_api import Page, expect

pytestmark = [pytest.mark.ui, pytest.mark.regression]


class TestCinescope:
    """Тесты для dev-cinescope.coconutqa.ru — регистрация, логин."""

    @pytest.mark.smoke
    @pytest.mark.smoke_register
    def test_text_box(self, page: Page):
        with allure.step("Открыть страницу регистрации"):
            page.goto('https://dev-cinescope.coconutqa.ru/register')
        user_email = f'test_{randint(1, 9999)}@email.qa'
        with allure.step("Заполнить форму регистрации"):
            page.locator('[name="fullName"]').fill('Жмышенко Валерий Альбертович')
            page.locator('[name="email"]').fill(user_email)
            page.locator('[name="password"]').fill('qwerty123Q')
            page.locator('[name="passwordRepeat"]').fill('qwerty123Q')
        with allure.step("Нажать «Зарегистрироваться»"):
            page.locator('button:has-text("Зарегистрироваться")').click()
        with allure.step("Дождаться редиректа на страницу логина"):
            page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
        with allure.step("Проверить сообщение «Подтвердите свою почту»"):
            expect(page.get_by_text("Подтвердите свою почту"), soft=True).to_be_visible(visible=True)



