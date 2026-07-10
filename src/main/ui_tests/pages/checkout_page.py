from playwright.sync_api import Page, expect
from src.main.ui_tests.utils.constants import Urls



class CheckoutPage:
    URL = Urls.CHECKOUT

    def __init__(self, page: Page):
        self.page = page
        self.first_name_input = page.locator("[data-test=\"firstName\"]")
        self.last_name_input = page.locator("[data-test=\"lastName\"]")
        self.postal_code_input = page.locator("[data-test=\"postalCode\"]")
        self.cancel_button = page.locator("[data-test=\"cancel\"]")
        self.continue_button = page.locator("[data-test=\"continue\"]")
        self.error_message = page.locator("[data-test=\"error\"]")
        self.finish_button = page.locator("[data-test=\"finish\"]")
        self.success_message = page.locator("[data-test=\"complete-header\"]")
        self.item_card = page.locator("[data-test=\"inventory-item\"]")
        self.item_total = page.locator("[data-test=\"subtotal-label\"]")
        self.tax_total = page.locator("[data-test=\"tax-label\"]")
        self.summary_total = page.locator("[data-test=\"total-label\"]")

    # --- Действия ---
    def back_to_cart(self):
        self.cancel_button.click()

    def start_checkout(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()

    # --- Методы для получения данных (для тестов) ---
    def get_error_text(self) -> str:
        return self.error_message.inner_text()

    def get_success_text(self) -> str:
        return self.success_message.inner_text()

    def get_item_count(self) -> int:
        return self.item_card.count()

    def get_item_names(self) -> list[str]:
        return self.item_card.locator(".inventory_item_name").all_text_contents()

    def get_item_total(self) -> float:
        # ждем появления элемента
        expect(self.item_total).to_be_visible()
        total_text = self.item_total.inner_text()
        return float(total_text.replace("Item total: $", ""))

    def get_tax_total(self) -> float:
        # ждем появления элемента
        expect(self.tax_total).to_be_visible()
        total_text = self.tax_total.inner_text()
        return float(total_text.replace("Tax: $", ""))

    def get_summary_total(self) -> float:
        # ждем появления элемента
        expect(self.summary_total).to_be_visible()
        total_text = self.summary_total.inner_text()
        return float(total_text.replace("Total: $", ""))