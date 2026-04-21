import pytest
import os
from datetime import datetime
from playwright.sync_api import Playwright
from pages.login_page import Login


@pytest.fixture
def browser_context(playwright:Playwright, request):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    yield page

    # 🔥 AFTER TEST EXECUTION
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_name = f"screenshots/FAIL_{request.node.name}_{timestamp}.png"

        try:
            if not page.is_closed():
                page.screenshot(path=file_name)
                print(f"\n Screenshot saved: {file_name}")
        except Exception as e:
            print(f"\n Screenshot failed: {e}")
    browser.close()

@pytest.fixture
def get_login_page(browser_context):
    page = browser_context
    login_page = Login(page)
    yield login_page

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)