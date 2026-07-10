from typing import List

import allure
from src.main.ui_tests.pages.basket_page import BasketPage
from playwright.sync_api import Page


class BasketSteps:
    def __init__(self, page: Page):
        self.page = page
        self.basket = BasketPage(page)

    @allure.step("Переходим на страницу корзины")
    def open_cart(self):
        self.basket.open_cart()
        return self

    @allure.step("Переходим на страницу checkout")
    def checkout(self):
        self.basket.checkout()
        return self

    @allure.step("Проверяем присутствует ли товар в корзине")
    def expect_item_in_cart(self, product_name: str):
        self.basket.expect_item_in_cart(product_name)
        return self

    @allure.step("Проверяем отсутствует ли товар в корзине")
    def expect_item_not_in_cart(self, product_name: str):
        self.basket.expect_item_not_in_cart(product_name)
        return self

    @allure.step("Удаляем товар из корзины")
    def remove_item(self, product_name: str):
        self.basket.expect_item_in_cart(product_name)
        self.basket.remove_item(product_name)
        self.basket.expect_item_not_in_cart(product_name)
        return self

    @allure.step("Получаем список с названиями всех товаров в корзине")
    def get_item_names(self) -> List[str]:
        items = self.basket.get_item_names()
        return items

    @allure.step("Получаем список цен всех товаров в корзине")
    def get_item_prices(self) -> List[float]:
        prices = self.basket.get_item_prices()
        return prices

    @allure.step("Получаем сумму стоимости всех товаров в корзине")
    def get_item_total_prices(self) -> float:
        price = self.basket.get_items_total_price()
        return price
