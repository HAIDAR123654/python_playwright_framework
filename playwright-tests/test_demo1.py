import time

from playwright.sync_api import sync_playwright, Page, expect

def test_verify_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://google.com")
        expect(page).to_have_title("Google")

def test_verify_content():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://google.com")
        page.get_by_role("combobox", name="Search").fill("Playwright Python")
        page.keyboard.press("Enter")

def test_extract_autosuggestions(playwright):
        browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://google.com")
        page.get_by_role("combobox", name="Search").fill("Playwright Python")
        # ---- first way to wait for the suggestion to open
        page.wait_for_selector("ul > li.sbct")
        suggestions = page.locator("ul > li.sbct")
        # expect(suggestions).to_have_count(10) --- second way to wait for the suggestion to open
        # expect(suggestions.first).to_be_visible() --- third way to wait for the suggestion to open
        all_texts = suggestions.all_inner_texts()
        print("all elements are", all_texts)

def test_store_session():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://www.saucedemo.com/")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        page.wait_for_url("**/inventory.html")
        context.storage_state(path="../auth.json")

def test_storage_state():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        # Load saved session
        context = browser.new_context(storage_state="auth.json", no_viewport=True)
        page = context.new_page()
        # Directly open dashboard
        page.goto("https://www.saucedemo.com/inventory.html")
        page.screenshot(path="dashboard.png")






