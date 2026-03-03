import os
from typing import Generator

import allure
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright

from common.tools import Tools
from constants import DEFAULT_UI_TIMEOUT
from models.page_object_models import CinescopRegisterPage
from models.pydantic_models import RegisteredUser
from utils.data_generator import DataGenerator


@pytest.fixture(scope="session")
def browser(playwright: Playwright) -> Generator[Browser, None, None]:
    with allure.step("Запуск браузера (session)"):
        browser_instance = playwright.chromium.launch(headless=False)
    yield browser_instance
    with allure.step("Закрытие браузера"):
        browser_instance.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    with allure.step("Создание контекста браузера"):
        context_instance = browser.new_context()
        context_instance.tracing.start(screenshots=True, snapshots=True, sources=True)
        context_instance.set_default_timeout(DEFAULT_UI_TIMEOUT)
    yield context_instance
    with allure.step("Остановка трассировки и закрытие контекста"):
        log_name = f"trace_{Tools.get_timestamp()}.zip"
        trace_path = Tools.files_dir("playwright_trace", log_name)
        context_instance.tracing.stop(path=trace_path)
        context_instance.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    with allure.step("Создание новой страницы"):
        page_instance = context.new_page()
    yield page_instance
    with allure.step("Закрытие страницы"):
        page_instance.close()


@pytest.fixture(scope="function")
def registered_user(page: Page) -> RegisteredUser:
    """Регистрирует нового пользователя на dev-cinescope и возвращает email и пароль."""
    with allure.step("Регистрация тестового пользователя"):
        register_page = CinescopRegisterPage(page)
        register_page.open()
        email = DataGenerator.generate_random_email()
        password = DataGenerator.generate_random_password()
        name = DataGenerator.generate_random_name()
        register_page.register(f"Test {name}", email, password, password)
        register_page.assert_was_redirect_to_login_page()
    return RegisteredUser(email=email, password=password)
