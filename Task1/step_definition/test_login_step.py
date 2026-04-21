from pytest_bdd import scenarios, parsers, given, when, then
from pages.login_page import Login

scenarios("../features/login.feature")

@given(parsers.re('User have the username as "(?P<user_name>.*)" and password as "(?P<password>.*)"'))
def given_user_enter_details(get_login_page:Login, user_name:str, password:str):
    page = get_login_page
    page.navigate()
    page.enter_user_name(user_name)
    page.enter_password(password)

@when('User logs clicks on the login button')
def when_user_clicks_login(get_login_page:Login):
    page = get_login_page
    page.click_login()

@then(parsers.parse('User should see "{result}"'))
def then_check_user_login_behaviour(get_login_page:Login, result:str):
    page = get_login_page
    if result == "success":
        page.check_home_page()
        page.take_screenshot("success_login")
    else:
        page.check_for_error()
        page.take_screenshot("login_error")
