from typing import Optional

import allure
from playwright.sync_api import Page, expect
from pytest_check import check


class PageAction:
    """Базовые действия со страницей: переходы, ввод, клики, ожидания, скриншоты. Наследуется страницами и компонентами."""

    def __init__(self, page: Page) -> None:
        self.page = page

    @allure.step("Переход на страницу: {url}")
    def open_url(self, url: str) -> None:
        """Открыть страницу по URL."""
        self.page.goto(url)

    @allure.step("Ввод текста '{text}' в поле '{locator}'")
    def enter_text_to_element(self, locator: str, text: str) -> None:
        """Ввести текст в элемент по локатору."""
        self.page.fill(locator, text)

    @allure.step("Клик по элементу '{locator}'")
    def click_element(self, locator: str) -> None:
        """Клик по элементу по локатору."""
        self.page.click(locator)

    @allure.step("Ожидание загрузки страницы: {url}")
    def wait_redirect_for_url(self, url: str) -> None:
        """Дождаться перехода на указанный URL (софт-ассерт через pytest-check)."""
        with check:
            expect(self.page).to_have_url(url)

    @allure.step("Получение текста элемента: {locator}")
    def get_element_text(self, locator: str) -> Optional[str]:
        """Получить текстовое содержимое элемента."""
        return self.page.locator(locator).text_content()

    @allure.step("Ожидание появления или исчезновения элемента: {locator}, state = {state}")
    def wait_for_element(self, locator: str, state: str = "visible") -> None:
        """Дождаться появления или исчезновения элемента (state: visible, hidden, attached, detached)."""
        self.page.locator(locator).wait_for(state=state)

    @allure.step("Скриншот текущей страиницы")
    def make_screenshot_and_attach_to_allure(self) -> None:
        """Сделать скриншот всей страницы и прикрепить к Allure-отчёту."""
        screenshot_path = "screenshot.png"
        self.page.screenshot(path=screenshot_path, full_page=True)  # full_page=True для скриншота всей страницы

        # Прикрепление скриншота к Allure-отчёту
        with open(screenshot_path, "rb") as file:
            allure.attach(file.read(), name="Screenshot after redirect", attachment_type=allure.attachment_type.PNG)

    @allure.step("Проверка всплывающего сообщения c текстом: {text}")
    def check_pop_up_element_with_text(self, text: str) -> None:
        with allure.step("Проверка появления алерта с текстом: '{text}'"):
            notification_locator = self.page.get_by_text(text)
            with check:
                expect(notification_locator).to_be_visible()

        with allure.step("Проверка исчезновения алерта с текстом: '{text}'"):
            with check:
                expect(notification_locator).not_to_be_visible()


class BasePage(PageAction):
    """Базовая логика, допустимая для всех страниц на сайте (шапка, переходы)."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.home_url = "https://dev-cinescope.coconutqa.ru/"

        # Общие локаторы для всех страниц на сайте
        self.home_button = "a[href='/' and text()='Cinescope']"
        self.all_movies_button = "a[href='/movies' and text()='Все фильмы']"

    @allure.step("Переход на главную страницу, из шапки сайта")
    def go_to_home_page(self) -> None:
        """Перейти на главную страницу по клику на логотип в шапке."""
        self.click_element(self.home_button)
        self.wait_redirect_for_url(self.home_url)

    @allure.step("Переход на страницу 'Все фильмы, из шапки сайта'")
    def go_to_all_movies(self) -> None:
        """Перейти на страницу «Все фильмы» по клику в шапке."""
        self.click_element(self.all_movies_button)
        self.wait_redirect_for_url(f"{self.home_url}movies")


class CinescopRegisterPage(BasePage):
    """Страница регистрации dev-cinescope: форма регистрации, редирект на логин, алерт."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.url = f"{self.home_url}register"

        # Локаторы элементов
        self.full_name_input = "input[name='fullName']"
        self.email_input = "input[name='email']"
        self.password_input = "input[name='password']"
        self.repeat_password_input = "input[name='passwordRepeat']"

        self.register_button = "button:has-text('Зарегистрироваться')"
        self.sign_button = "a[href='/login' and text()='Войти']"

    # Локальные action методы
    @allure.step("Открыть страницу регистрации")
    def open(self) -> None:
        """Открыть страницу регистрации."""
        self.open_url(self.url)

    @allure.step("Заполнить форму и отправить регистрацию")
    def register(self, full_name: str, email: str, password: str, confirm_password: str) -> None:
        """Заполнить все поля формы регистрации и нажать кнопку «Зарегистрироваться»."""
        self.enter_text_to_element(self.full_name_input, full_name)
        self.enter_text_to_element(self.email_input, email)
        self.enter_text_to_element(self.password_input, password)
        self.enter_text_to_element(self.repeat_password_input, confirm_password)

        self.click_element(self.register_button)

    @allure.step("Проверить редирект на страницу логина")
    def assert_was_redirect_to_login_page(self) -> None:
        """Проверить, что после регистрации произошёл редирект на страницу логина."""
        self.wait_redirect_for_url(f"{self.home_url}login")

    @allure.step("Проверить появление алерта «Подтвердите свою почту»")
    def assert_allert_was_pop_up(self) -> None:
        """Проверить появление и исчезновение алерта «Подтвердите свою почту»."""
        self.check_pop_up_element_with_text("Подтвердите свою почту")


class CinescopLoginPage(BasePage):
    """Страница входа dev-cinescope: форма логина, редирект на главную, алерт."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.url = f"{self.home_url}login"

        # Локаторы элементов
        self.email_input = "input[name='email']"
        self.password_input = "input[name='password']"

        self.login_button = "button:has-text('Войти')"
        self.register_button = "a[href='/register' and text()='Зарегистрироваться']"

    # Локальные action методы
    @allure.step("Открыть страницу входа")
    def open(self) -> None:
        """Открыть страницу входа."""
        self.open_url(self.url)

    @allure.step("Ввести учётные данные и войти")
    def login(self, email: str, password: str) -> None:
        """Ввести email и пароль, нажать кнопку «Войти»."""
        self.enter_text_to_element(self.password_input, password)
        self.enter_text_to_element(self.email_input, email)
        self.click_element(self.login_button)

    @allure.step("Проверить редирект на главную страницу")
    def assert_was_redirect_to_home_page(self) -> None:
        """Проверить, что после входа произошёл редирект на главную страницу."""
        self.wait_redirect_for_url(self.home_url)

    @allure.step("Проверить появление алерта «Вы вошли в аккаунт»")
    def assert_allert_was_pop_up(self) -> None:
        """Проверить появление и исчезновение алерта «Вы вошли в аккаунт»."""
        self.check_pop_up_element_with_text("Вы вошли в аккаунт")
