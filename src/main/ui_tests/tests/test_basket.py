from src.main.ui_tests.steps.catalog_steps import CatalogSteps
from src.main.ui_tests.steps.basket_steps import BasketSteps

class TestBasket:
    def test_add_item_and_check_in_cart(self, page):

        PRODUCT = "Sauce Labs Backpack"

        catalog = CatalogSteps(page)
        basket = BasketSteps(page)

        catalog.login("standard_user", "secret_sauce")

        # Добавляем товар в корзину
        catalog.add_to_cart(PRODUCT)

        # Переходим в корзину
        basket.open_cart()
        basket.expect_item_in_cart(PRODUCT)



    def test_add_items_and_check_in_cart(self, page):

        PRODUCT1 = "Test.allTheThings() T-Shirt (Red)"
        PRODUCT2 = "Sauce Labs Fleece Jacket"
        PRODUCT3 = "Sauce Labs Backpack"

        catalog = CatalogSteps(page)
        basket = BasketSteps(page)

        catalog.login("standard_user", "secret_sauce")

        # Добавляем товар в корзину
        catalog.add_to_cart(PRODUCT1)
        catalog.add_to_cart(PRODUCT2)
        catalog.add_to_cart(PRODUCT3)

        # Проверка наличия товара в корзине
        basket.open_cart()
        basket.expect_item_in_cart(PRODUCT1)
        basket.expect_item_in_cart(PRODUCT2)
        basket.expect_item_in_cart(PRODUCT3)




    def test_remove_item_from_cart(self, page):

        PRODUCT1 = "Test.allTheThings() T-Shirt (Red)"
        PRODUCT2 = "Sauce Labs Fleece Jacket"
        PRODUCT3 = "Sauce Labs Backpack"

        catalog = CatalogSteps(page)
        basket = BasketSteps(page)

        catalog.login("standard_user", "secret_sauce")

        # Добавляем Sauce Labs Backpack
        catalog.add_to_cart(PRODUCT1)
        catalog.add_to_cart(PRODUCT2)
        catalog.add_to_cart(PRODUCT3)

        # Переходим в корзину
        basket.open_cart()

        #Удаляем товар из корзины
        basket.remove_item(PRODUCT1)
        basket.remove_item(PRODUCT2)
        basket.remove_item(PRODUCT3)
