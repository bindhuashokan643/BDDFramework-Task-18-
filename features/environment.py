from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.driver_factory import DriverFactory


def before_scenario(context, scenario):
    context.driver = DriverFactory.get_driver()
    context.login_page = LoginPage(context.driver)
    context.dashboard_page = DashboardPage(context.driver)

def after_scenario(context, scenario):
    if scenario.status=="failed":
        context.driver.save_screenshot(f"screenshot/{scenario.name}.png")

    context.driver.quit()