from playwright.sync_api import Playwright
import pytest

from pages.shopping_cart_page import ShoppingPage

@pytest.fixture
def browser_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    yield page
    browser.close()


@pytest.fixture
def shopping_page(browser_context):
    page = browser_context
    shop_page = ShoppingPage(page)
    return shop_page

@pytest.fixture
def context():
    yield {}