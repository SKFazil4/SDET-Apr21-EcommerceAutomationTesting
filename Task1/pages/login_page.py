from playwright.sync_api import Page, expect
import os
from datetime import datetime

class Login:
    def __init__(self, page:Page):
        self.page = page
        self.errors = ["Epic sadface: Username and password do not match any user in this service", "Epic sadface: Username is required", "Epic sadface: Password is required", "Epic sadface: Sorry, this user has been locked out."]

    def take_screenshot(self, name:str="screenshot"):
        folder = "screenshots"
        os.makedirs(folder, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"{folder}/{name}_{timestamp}.png"

        self.page.screenshot(path=file_path)
        print(f"Sceenshot saved: {file_path}")

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def enter_user_name(self, user_name):
        self.page.locator('#user-name').fill(user_name)

    def enter_password(self, password):
        self.page.locator('#password').fill(password)

    def click_login(self):
        self.page.locator('#login-button').click()

    def check_home_page(self):
        expect(self.page.locator('.app-logo')).to_be_visible(timeout=5000)

    def check_for_error(self):
        assert self.page.locator('[data-test="error"]').text_content().strip() in self.errors