from playwright.sync_api import expect
from src.main.ui_tests.pages.login_page import LoginPage
from src.main.ui_tests.steps.login_steps import LoginSteps
from src.main.ui_tests.steps.catalog_steps import CatalogSteps


class TestAuth:
    def test_auth(self, page):
        steps = LoginSteps(page)
        steps.open_login_page().login("standard_user", "secret_sauce")

        # Проверяем, что мы на странице каталога после успешного логина
        steps = CatalogSteps(page)
        assert steps.get_products_count() > 0, "Ожидаем товары на странице каталога"


    def test_login_locked_out_user(self, page):
        steps = LoginSteps(page)
        steps.open_login_page().login("locked_out_user", "secret_sauce")

        # Получаем текст ошибки и assert в тесте
        error_text = steps.login_page.get_error_text()
        assert "locked out" in error_text, "Ожидаем сообщение о заблокированном пользователе"


class TestLogout:
    def test_logout(self, page):
        login = LoginSteps(page)
        catalog = CatalogSteps(page)
        login.open_login_page().login("standard_user", "secret_sauce")

        # Проверяем, что мы на странице каталога после успешного логина
        assert catalog.get_products_count() > 0, "Ожидаем товары на странице каталога"

        catalog.logout()

        # Проверяем, что вернулись на страницу логина
        expect(page).to_have_url(LoginPage.URL)


    def test_logout_visual_user(self, page):
        login = LoginSteps(page)
        catalog = CatalogSteps(page)
        login.open_login_page().login("visual_user", "secret_sauce")

        # Проверяем, что мы на странице каталога после успешного логина
        assert catalog.get_products_count() > 0, "Ожидаем товары на странице каталога"

        catalog.logout()

        # Проверяем, что вернулись на страницу логина
        expect(page).to_have_url(LoginPage.URL)
