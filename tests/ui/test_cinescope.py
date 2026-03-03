from random import randint

import allure
import pytest
from playwright.sync_api import Page, expect
from pytest_check import check

from models.page_object_models import CinescopLoginPage, CinescopRegisterPage
from utils.data_generator import DataGenerator

pytestmark = [pytest.mark.ui, pytest.mark.regression]

@allure.epic("UI")
@allure.feature("dev-cinescope.coconutqa.ru")
@allure.label("qa_name", "Viktor")
class TestCinescope:
    """Тесты для dev-cinescope.coconutqa.ru — регистрация, логин."""

    @pytest.mark.smoke
    @pytest.mark.smoke_register
    def test_register_by_name_locators(self, page: Page):
        """Регистрация: локаторы по name."""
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
            with check:
                expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()

    def test_register_by_css(self, page: Page):
        """Регистрация: CSS-селекторы."""
        with allure.step("Открыть страницу регистрации"):
            page.goto('https://dev-cinescope.coconutqa.ru/register')
        user_email = f'test_{randint(1, 9999)}@email.qa'
        with allure.step("Заполнить форму (CSS)"):
            page.locator('input[name="fullName"]').fill('Жмышенко Валерий Альбертович')
            page.locator('input[name="email"]').fill(user_email)
            page.locator('input[name="password"]').fill('qwerty123Q')
            page.locator('input[name="passwordRepeat"]').fill('qwerty123Q')
        with allure.step("Нажать кнопку (CSS по тексту)"):
            page.locator('button:has-text("Зарегистрироваться")').click()
        with allure.step("Дождаться редиректа и проверить сообщение"):
            page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
            with check:
                expect(page.locator('text=Подтвердите свою почту')).to_be_visible()

    def test_register_by_xpath(self, page: Page):
        """Регистрация: XPath."""
        with allure.step("Открыть страницу регистрации"):
            page.goto('https://dev-cinescope.coconutqa.ru/register')
        user_email = f'test_{randint(1, 9999)}@email.qa'
        with allure.step("Заполнить форму (XPath)"):
            page.locator('//input[@name="fullName"]').fill('Жмышенко Валерий Альбертович')
            page.locator('//input[@name="email"]').fill(user_email)
            page.locator('//input[@name="password"]').fill('qwerty123Q')
            page.locator('//input[@name="passwordRepeat"]').fill('qwerty123Q')
        with allure.step("Нажать кнопку (XPath по тексту)"):
            page.locator('//button[contains(text(), "Зарегистрироваться")]').click()
        with allure.step("Дождаться редиректа и проверить сообщение"):
            page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
            with check:
                expect(page.locator('//*[contains(text(), "Подтвердите свою почту")]')).to_be_visible()

    def test_register_by_role_and_placeholder(self, page: Page):
        """Регистрация: get_by_role и get_by_placeholder."""
        with allure.step("Открыть страницу регистрации"):
            page.goto('https://dev-cinescope.coconutqa.ru/register')
        user_email = f'test_{randint(1, 9999)}@email.qa'
        with allure.step("Заполнить форму (role/placeholder)"):
            page.get_by_placeholder("Имя Фамилия Отчество").fill('Жмышенко Валерий Альбертович')
            page.get_by_placeholder("Email").fill(user_email)
            page.get_by_placeholder("Пароль", exact=True).first.fill('qwerty123Q')
            page.get_by_placeholder("Повторите пароль").fill('qwerty123Q')
        with allure.step("Нажать кнопку по роли"):
            page.get_by_role('button', name='Зарегистрироваться').click()
        with allure.step("Дождаться редиректа и проверить сообщение"):
            page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
            with check:
                expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()

    def test_register_by_mixed_selectors(self, page: Page):
        """Регистрация: комбинированные локаторы (type, nth, get_by_text)."""
        with allure.step("Открыть страницу регистрации"):
            page.goto('https://dev-cinescope.coconutqa.ru/register')
        user_email = f'test_{randint(1, 9999)}@email.qa'
        with allure.step("Заполнить форму (смешанные селекторы)"):
            page.locator('[name="fullName"]').fill('Жмышенко Валерий Альбертович')
            page.locator('input[type="email"]').fill(user_email)
            page.locator('input[type="password"]').nth(0).fill('qwerty123Q')
            page.locator('input[type="password"]').nth(1).fill('qwerty123Q')
        with allure.step("Нажать кнопку по тексту"):
            page.locator('button:has-text("Зарегистрироваться")').click()
        with allure.step("Дождаться редиректа и проверить сообщение"):
            page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
            with check:
                expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()

@allure.epic("Тестирование UI")
@allure.feature("Тестирование Страницы Login")
@allure.label("qa_name", "Viktor")
@pytest.mark.regression
class TestloginPage:
    """Тесты страницы входа (логин) dev-cinescope через Page Object."""

    @allure.title("Проведение успешного входа в систему")
    def test_login_by_ui(self, registered_user, page: Page):
        """Успешный вход по учётным данным зарегистрированного пользователя (фикстура), проверка редиректа и алерта."""
        login_page = CinescopLoginPage(page)

        with allure.step("Открыть страницу входа и выполнить логин"):
            login_page.open()
            login_page.login(registered_user.email, registered_user.password)

        with allure.step("Проверить редирект на главную"):
            login_page.assert_was_redirect_to_home_page()

        with allure.step("Сделать скриншот и прикрепить к отчёту"):
            login_page.make_screenshot_and_attach_to_allure()

        with allure.step("Проверить появление и исчезновение алерта"):
            login_page.assert_allert_was_pop_up()


@allure.epic("Тестирование UI")
@allure.feature("Тестирование Страницы Register")
@allure.label("qa_name", "Viktor")
@pytest.mark.regression
class TestRegisterPage:
    """Тесты страницы регистрации dev-cinescope через Page Object."""

    @allure.title("Проведение успешной регистрации")
    def test_register_by_ui(self, page: Page):
        """Успешная регистрация с сгенерированными данными, проверка редиректа на логин, скриншот и алерт."""
        with allure.step("Подготовка данных для регистрации"):
            random_email = DataGenerator.generate_random_email()
            random_name = DataGenerator.generate_random_name()
            random_password = DataGenerator.generate_random_password()

        register_page = CinescopRegisterPage(page)

        with allure.step("Открыть страницу регистрации и отправить форму"):
            register_page.open()
            register_page.register(f"PlaywrightTest {random_name}", random_email, random_password, random_password)

        with allure.step("Проверить редирект на страницу логина"):
            register_page.assert_was_redirect_to_login_page()

        with allure.step("Сделать скриншот и прикрепить к отчёту"):
            register_page.make_screenshot_and_attach_to_allure()

        with allure.step("Проверить появление и исчезновение алерта"):
            register_page.assert_allert_was_pop_up()