import allure
from src.main.ui_tests.pages.checkout_page import CheckoutPage
from playwright.sync_api import Page
from src.main.ui_tests.fixtures.checkout_fixture import get_item_price


class CheckoutSteps:
    def __init__(self, page: Page):
        self.page = page
        self.checkout = CheckoutPage(page)

    @allure.step("Заполняем данные и переходим ко второму шагу checkout")
    def start_checkout(self, first_name: str, last_name: str, postal_code: str):
        self.checkout.start_checkout(first_name, last_name, postal_code)
        return self

    @allure.step("Оформляем заказа")
    def finish_checkout(self):
        self.checkout.finish_checkout()
        return self

    @allure.step("Получаем текст ошибки и сравниваем с ожидаемым")
    def get_error_text(self):
        text = self.checkout.get_error_text()
        assert "Error: Postal Code is required" in text
        return self

    @allure.step("Получаем текст сообщения об удачном оформлении заказа и сравниваем с ожидаемым")
    def get_success_text(self):
        text = self.checkout.get_success_text()
        assert "Thank you for your order!" in text
        return self

    @allure.step("Получаем количество товаров в заказе")
    def get_item_count(self) -> int:
        count = self.checkout.get_item_count()
        return count

    @allure.step("Получаем общую стоимость товаров и сравниваем ее с суммой стоимостей всех товаров")
    def get_item_total(self, get_item_price) -> float:
        item_total = round(self.checkout.get_item_total(), 2)
        names = self.checkout.get_item_names()
        assert item_total == sum(get_item_price(name) for name in names)
        return item_total

    @allure.step("Получаем итоговую сумму налога")
    def get_tax_total(self) -> float:
        tax_total = self.checkout.get_tax_total()
        return tax_total

    @allure.step("Получаем итоговую суммарную стоимость заказа")
    def get_summary_total(self) -> float:
        sum_total = self.checkout.get_summary_total()
        return sum_total
