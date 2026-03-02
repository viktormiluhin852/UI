from datetime import date
from pathlib import Path

import allure
import pytest
from playwright.sync_api import Page, expect
from pytest_check import check
import time

RESOURCES_DIR = Path(__file__).resolve().parent.parent.parent / "resources"

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@allure.epic("UI")
@allure.feature("DemoQa — элементы, формы, динамические свойства")
@allure.label("qa_name", "Viktor")
class TestDemoQa:
    """Тесты для demoqa.com — элементы, формы, динамические свойства."""

    @pytest.mark.smoke
    @pytest.mark.smoke_radio_button
    def test_radio_button_active_state(self, page: Page):
        """
        Проверка активности 2 радиобаттонов и неактивности 3-го.
        """
        with allure.step("Открыть страницу Radio Button"):
            page.goto("https://demoqa.com/radio-button")
        with allure.step("Дождаться появления радиобаттонов"):
            page.wait_for_selector("#yesRadio", state="visible", timeout=10000)
            page.wait_for_selector("#impressiveRadio", state="visible", timeout=10000)
            page.wait_for_selector("#noRadio", state="visible", timeout=10000)
        with allure.step("Проверить видимость всех радиобаттонов"):
            with check:
                expect(page.locator("#yesRadio")).to_be_visible()
            with check:
                expect(page.locator("#impressiveRadio")).to_be_visible()
            with check:
                expect(page.locator("#noRadio")).to_be_visible()
        with allure.step("Проверить: Yes и Impressive доступны, No недоступен"):
            with check:
                expect(page.locator("#yesRadio")).to_be_enabled()
            with check:
                expect(page.locator("#impressiveRadio")).to_be_enabled()
            with check:
                expect(page.locator("#noRadio")).to_be_disabled()

    @pytest.mark.smoke
    @pytest.mark.smoke_radio_button
    def test_expect(self, page: Page):
        """
        Радиобаттоны: один недоступен (No), два доступны; клик по Yes — проверка checked/not checked.
        """
        with allure.step("Открыть страницу Radio Button"):
            page.goto("https://demoqa.com/radio-button")
        yes_radio = page.get_by_role("radio", name="Yes")
        impressive_radio = page.get_by_role("radio", name="Impressive")
        no_radio = page.get_by_role("radio", name="No")
        with allure.step("Проверить доступность: No disabled, Yes и Impressive enabled"):
            with check:
                expect(no_radio).to_be_disabled()
            with check:
                expect(yes_radio).to_be_enabled()
            with check:
                expect(impressive_radio).to_be_enabled()
        with allure.step("Выбрать Yes по лейблу"):
            page.locator('[for="yesRadio"]').click()
        with allure.step("Проверить: Yes отмечен, Impressive не отмечен"):
            with check:
                expect(yes_radio).to_be_checked()
            with check:
                expect(impressive_radio).not_to_be_checked()

    @pytest.mark.smoke
    @pytest.mark.smoke_checkbox
    def test_checkbox_home_desktop_visibility(self, page: Page):
        """
        Проверка видимости: Home виден, Desktop не виден → клик по тогглу → Desktop виден.
        """
        with allure.step("Открыть страницу Checkbox"):
            page.goto("https://demoqa.com/checkbox")
        home = page.get_by_text("Home", exact=True).first
        desktop = page.get_by_text("Desktop", exact=True).first
        with allure.step("Проверить: Home виден, Desktop не виден"):
            with check:
                expect(home).to_be_visible()
            with check:
                expect(desktop).not_to_be_visible()
        with allure.step("Раскрыть список (клик по тогглу)"):
            page.locator(".rc-tree-switcher").click()
        with allure.step("Проверить, что Desktop виден"):
            with check:
                expect(desktop).to_be_visible()

    @pytest.mark.slow
    def test_dynamic_properties_visible_after(self, page: Page):
        """
        Кнопка «Visible After 5 Seconds» изначально отсутствует, появляется через ~5 сек.
        """
        with allure.step("Открыть страницу Dynamic Properties"):
            page.goto("https://demoqa.com/dynamic-properties")
        visible_after_btn = page.locator("#visibleAfter")
        with allure.step("Проверить, что кнопка изначально не видна"):
            with check:
                expect(visible_after_btn).not_to_be_visible()
        with allure.step("Дождаться появления кнопки (до 10 сек)"):
            visible_after_btn.wait_for(state="visible", timeout=10000)
        with allure.step("Проверить, что кнопка видна"):
            with check:
                expect(visible_after_btn).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.smoke_text_box
    def test_text_box(self, page: Page):
        with allure.step("Открыть страницу Text Box"):
            page.goto('https://demoqa.com/text-box')

        with allure.step("Заполнить все поля"):
            page.locator('#userName').fill('testQa')
            page.locator('#userEmail').fill('testemail@qa.com')
            page.locator('#currentAddress').fill('testAddress')
            page.locator('#permanentAddress').fill('testPermamentAddress')
        with allure.step("Нажать Submit"):
            page.locator('#submit').click()

        with allure.step("Проверить вывод данных"):
            with check:
                expect(page.locator("#output #name")).to_have_text("Name:testQa")
            with check:
                expect(page.locator('#output #email')).to_have_text('Email:testemail@qa.com')
            with check:
                expect(page.locator('#output #currentAddress')).to_have_text('Current Address :testAddress')
            with check:
                expect(page.locator('#output #permanentAddress')).to_have_text('Permananet Address :testPermamentAddress')

    @pytest.mark.smoke
    @pytest.mark.smoke_webtables
    def test_button_add(self, page: Page):
        with allure.step("Открыть страницу Web Tables"):
            page.goto('https://demoqa.com/webtables')
        with allure.step("Нажать Add"):
            page.locator("button").get_by_text('Add').click()
        with allure.step("Проверить появление формы регистрации"):
            with check:
                expect(page.get_by_text("Registration Form")).to_be_visible()
        with allure.step("Заполнить форму и отправить"):
            page.get_by_placeholder("First Name").fill("testFirstName")
            page.get_by_placeholder("Last Name").fill("testLastName")
            page.get_by_placeholder("name@example.com").fill("my_name@qa.com")
            page.get_by_placeholder("Age").fill("24")
            page.get_by_placeholder("Salary").fill("2400")
            page.get_by_placeholder("Department").fill("IT")
            page.get_by_text("Submit").click()
        with allure.step("Проверить, что кнопка Add снова видна"):
            with check:
                expect(page.locator("button").get_by_text('Add')).to_be_visible()

    @pytest.mark.slow
    def test_button_fill_form(self, page: Page):
        with allure.step("Открыть Practice Form"):
            page.goto('https://demoqa.com/automation-practice-form')
        with allure.step("Заполнить ФИО, email, пол, телефон"):
            page.get_by_placeholder("First Name").fill("testFirstName")
            page.get_by_placeholder("Last Name").fill("testLastName")
            page.get_by_placeholder("name@example.com").fill("my_name@qa.com")
            page.check("#gender-radio-1")
            page.get_by_placeholder("Mobile Number").fill("9999999999")
        with allure.step("Проверить, что в поле даты по умолчанию отображается текущая дата"):
            today_str = f"{date.today().day:02d} {date.today().strftime('%b')} {date.today().year}"
            with check:
                expect(page.locator("#dateOfBirthInput")).to_have_value(today_str)
        with allure.step("Выбрать дату рождения (10-е число текущего месяца)"):
            page.locator("#dateOfBirthInput").click()
            page.locator(".react-datepicker").wait_for(state="visible")
            page.locator(".react-datepicker__day--010:not(.react-datepicker__day--outside-month)").first.click()
            expected_date = f"10 {date.today().strftime('%b')} {date.today().year}"
            with check:
                expect(page.locator("#dateOfBirthInput")).to_have_value(expected_date)
        with allure.step("Заполнить Subjects, Hobbies, Address"):
            page.locator("#subjectsContainer div").nth(3).click()
            page.locator("#subjectsInput").fill("E")
            page.get_by_role("option", name="English").click()
            page.check("#hobbies-checkbox-1")
            page.get_by_placeholder("Current Address").fill("Adress")
        with allure.step("Загрузить файл"):
            page.get_by_role("button", name="Choose File").set_input_files(str(RESOURCES_DIR / "test_image.jpg"))
        with allure.step("Выбрать State и City"):
            page.locator("#state svg").click()
            page.get_by_role("option", name="NCR").click()
            page.locator("#city svg").click()
            page.get_by_role("option", name="Delhi").click()
        with allure.step("Проверить футер и отправить форму"):
            with check:
                expect(page.locator("footer span")).to_contain_text("© 2013-")
            page.locator("#submit").click()
        with allure.step("Проверить сообщение об успешной отправке"):
            with check:
                expect(page.get_by_text("Thanks for submitting the form")).to_be_visible()
        time.sleep(10)




