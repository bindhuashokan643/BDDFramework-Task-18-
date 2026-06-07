from behave import *
from pages.login_page import LoginPage
from utils.config import Config

@given("User opens Zen Portal")
def step_impl(context):
    context.driver.get(Config.URL)
    context.login = LoginPage(context.driver)

@when("User enters valid username and password")
def step_impl(context):
    context.login.enter_username(Config.USERNAME)
    context.login.enter_password(Config.PASSWORD)

@when("User enters invalid username and password")
def step_impl(context):
    context.login.enter_username(Config.INVALID_USERNAME)
    context.login.enter_password(Config.INVALID_PASSWORD)

@when("Click Login button")
def step_impl(context):
    context.login.click_login()

@then("Login should be successful")
def step_impl(context):
    print("URL = ", context.driver.current_url)
    print("Title = ", context.driver.title)
    assert len(context.driver.title) > 0

@then("Login should fail")
def step_impl(context):
    assert "login" in context.driver.current_url.lower()

@then("Username textbox should exist")
def step_impl(context):
    assert context.login.is_username_present()

@then("Password textbox should exist")
def step_impl(context):
    assert context.login.is_password_present()

@then("Submit button should exist")
def step_impl(context):
    assert context.driver.find_element(*context.login.submit)