from behave import *
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.config import Config

@given("User logged into portal")
def step_impl(context):

    context.driver.get(Config.URL)

    login = LoginPage(context.driver)

    login.enter_username(Config.USERNAME)
    login.enter_password(Config.PASSWORD)
    login.click_login()

    context.dashboard = DashboardPage(context.driver)

@when("User clicks logout button")
def step_impl(context):
    assert "sign-in" in context.driver.current_url.lower()

@then("User should logout successfully")
def step_impl(context):
    assert "sign-in" in context.driver.current_url.lower()