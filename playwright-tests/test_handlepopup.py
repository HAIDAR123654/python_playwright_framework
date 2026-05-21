
from playwright.sync_api import sync_playwright, expect

def test_handlepopup(playwright):
    browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    parent_page = context.new_page()
    parent_page.goto("https://testautomationpractice.blogspot.com/")
    
    def handle_popup(popup):
        print("\n","popup opened")
        popup.wait_for_load_state()
        print(popup.title())
        popup.screenshot(path=f"screenshots/popup.png")
        

    parent_page.on("popup", handle_popup)
    # parent_page.on("popup", lambda popup: popup.wait_for_load_state())
    parent_page.get_by_role("button", name="Popup Windows").click()
    parent_page.wait_for_timeout(5000)
    total_popups = context.pages
    print("total window - ", len(total_popups))

    # for pop_up in total_popups:
    #     if pop_up.title() == "Selenium":
    #         pop_up.get_by_role("button", name="Toggle navigation").click()
    #         pop_up.get_by_text("Projects").click()
    #         break

def test_handlepopup_with_expect_popup(playwright):
    browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    parent_page = context.new_page()
    parent_page.goto("https://testautomationpractice.blogspot.com/")

    with context.expect_page() as p1:
        parent_page.get_by_role("button",name="Popup Windows").click()

    popup1 = p1.value
    popup1.wait_for_load_state()
    print("\n",popup1.title())

def test_handle_multiple_popups():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        main_page = context.new_page()

        # 1. Create a list to store the new popup pages
        opened_pages = []

        # 2. Define a listener function to capture new pages
        def on_page(new_page):
            opened_pages.append(new_page)
            print(f"Captured popup: {new_page.url}")

        # 3. Register the listener in the context
        context.on("page", on_page)

        # 4. Perform the click that opens multiple windows
        main_page.goto("https://testautomationpractice.blogspot.com/")
        main_page.get_by_role("button",name="Popup Windows").click()

        # 5. Wait briefly for all popups to initialize if needed,
        main_page.wait_for_timeout(3000)
        # You can now interact with specific windows via the list
        for popup in opened_pages:
            popup.wait_for_load_state()
            print(f"Window title: {popup.title()}")
            # Perform actions like p.close() or p.bring_to_front()

















