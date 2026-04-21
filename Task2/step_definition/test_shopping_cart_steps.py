from pytest_bdd import scenarios, parsers, given, when, then
from pages.shopping_cart_page import ShoppingPage

scenarios("../features/shopping_cart.feature")

@given("User go to the given portal")
def users_goes_to_portal(shopping_page:ShoppingPage):
    shopping_page.navigate()

@when(parsers.parse('User selects small size "{dress_size}"'))
def when_user_selects_dress_size(shopping_page:ShoppingPage, dress_size:str):
    shopping_page.select_size(dress_size)

@when(parsers.parse('User selects the product which is lesser than {amount:d} dollars'))
def when_user_product_has_lesser_amount(shopping_page:ShoppingPage, amount:int):
    shopping_page.add_product_lesser_amount(amount)

@when("User adds 1 more quantity in the cart")
def when_add_an_extra_quantity(shopping_page:ShoppingPage):
    shopping_page.add_extra_product()

@when("User checkout the cart")
def when_user_checkout_cart(shopping_page:ShoppingPage, context:dict):
    message = shopping_page.checkout_products()
    context["message"] = message

@then("Check alert popout should match the cart amount")
def then_check_alert_amount_match_cart_amount(shopping_page:ShoppingPage, context:dict):
    message = context["message"]
    shopping_page.get_cart_total(message)