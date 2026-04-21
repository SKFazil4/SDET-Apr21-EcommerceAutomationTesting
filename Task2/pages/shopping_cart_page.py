from playwright.sync_api import Page, expect


class ShoppingPage:
    def __init__(self, page:Page):
        self.page = page

    def navigate(self):
        self.page.goto("https://react-shopping-cart-67954.firebaseapp.com/")

    def select_size(self,dress_size:str):
        self.page.locator(f'label:has(input[value="{dress_size}"])').click()

    def add_product_lesser_amount(self, amount:int):
        products = self.page.locator(".sc-124al1g-2")
        expect(products).to_have_count(2)
        count = products.count()
        for i in range(count):
            product = products.nth(i)
            price_text = product.locator("b").first.text_content()
            price = float(price_text.strip())

            if price < amount:
                product.get_by_role("button",name="Add to cart").click()

    def add_extra_product(self):
        products = self.page.locator(".sc-11uohgb-0")
        count = products.count()
        for i in range(count):
            product = products.nth(i)
            product.get_by_role("button", name="+").click()

    def checkout_products(self):
        message = {}

        def handle_dialog(dialog):
            message["text"] = dialog.message
            dialog.accept()

        self.page.on("dialog", handle_dialog)
        self.page.get_by_role("button", name="Checkout").click()

        return message.get("text")

    def get_cart_total(self, message):
        cart_amount = float(self.page.locator(".sc-1h98xa9-9").text_content().split(" ")[-1])
        dialog_box = float(message.split(" ")[-1])
        assert cart_amount == dialog_box


