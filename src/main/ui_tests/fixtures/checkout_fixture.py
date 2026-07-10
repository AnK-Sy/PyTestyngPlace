import pytest
from playwright.sync_api import Page


@pytest.fixture
def get_item_price(page: Page):
    def _get_item_price(item: str) -> float:
        item_card = page.locator(".cart_item", has_text=item)
        item_price = item_card.locator(".inventory_item_price").inner_text()
        return float(item_price.replace("$", ""))

    return _get_item_price