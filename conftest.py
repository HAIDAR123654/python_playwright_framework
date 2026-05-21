import pytest
from playwright.sync_api import sync_playwright, expect
import re
from utils.config import Config

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev")
    parser.addoption("--browser_name",action="store",default="all")

@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")
    return Config(env)

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session", params=["chromium", "firefox", "webkit"])
def browser(request, playwright_instance):
    browser_option = request.config.getoption("--browser_name")
    browser_name = request.param
    # Skip unwanted browsers
    if browser_option != "all" and browser_name != browser_option:
        pytest.skip()
    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=False, args=["--start-maximized"])
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context(no_viewport=True)
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    opened_pages = []
    def on_page(new_page):
        expect(new_page).to_have_url(re.compile("https://.*"))
        new_page.wait_for_load_state()
        opened_pages.append(new_page)
    context.on("page", on_page)

    page = context.new_page()
    yield page, opened_pages
    page.close()


