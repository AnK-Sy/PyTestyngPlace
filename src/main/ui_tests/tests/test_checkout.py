from src.main.ui_tests.steps.catalog_steps import CatalogSteps
from src.main.ui_tests.steps.basket_steps import BasketSteps
from src.main.ui_tests.steps.checkout_steps import CheckoutSteps



def test_e2e(page, get_item_price):

    PRODUCT1 = "Test.allTheThings() T-Shirt (Red)"
    PRODUCT2 = "Sauce Labs Fleece Jacket"
    PRODUCT3 = "Sauce Labs Backpack"

    catalog = CatalogSteps(page)
    basket = BasketSteps(page)
    checkout = CheckoutSteps(page)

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

    basket.checkout()

    # Заполнение данных
    checkout.start_checkout(first_name="Bebebe", last_name="Bababa", postal_code="012345")

    # Проверка корзины
    assert checkout.get_item_count() == 3

    #Проверка итоговой стоимости
    assert checkout.get_item_total(get_item_price) + checkout.get_tax_total() == checkout.get_summary_total()

    #Проверка завершения заказа
    checkout.finish_checkout().get_success_text()





def test_checkout_invalid(page):

    PRODUCT1 = "Test.allTheThings() T-Shirt (Red)"
    PRODUCT2 = "Sauce Labs Fleece Jacket"
    PRODUCT3 = "Sauce Labs Backpack"

    catalog = CatalogSteps(page)
    basket = BasketSteps(page)
    checkout = CheckoutSteps(page)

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

    basket.checkout()

    # Заполнение данных
    checkout.start_checkout(first_name="Bebebe", last_name="Bababa", postal_code="").get_error_text()




