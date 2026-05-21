import pytest
from playwright.sync_api import expect
import re

@pytest.mark.sanity
def test_handle_multiple_popups(page):
    my_page, give_opened_pages = page
    my_page.goto("https://testautomationpractice.blogspot.com/")
    my_page.get_by_role("button",name="Popup Windows").click()

    flag = False

    while True:
        if not flag:
            for popup in give_opened_pages:
                if popup.title() == "Selenium":
                    popup.get_by_role("button", name="Toggle navigation").click()
                    popup.get_by_text("Projects").click()
                    expect(popup.get_by_role("heading", name="Simple and concise")).to_be_visible()
                    # learn_more_locator = popup.locator("css=.card-body").get_by_role("link", name=re.compile(r"LEARN MORE.*", re.IGNORECASE))
                    learn_more_locator = popup.locator(".card-body:has-text('Learn more')")
                    # learn_more_locator = popup.locator(".card .selenium-button-container")
                    learn_more_locator.scroll_into_view_if_needed()
                    learn_more_locator.click()
                    expect(popup.get_by_role("heading", name="Development Partners")).to_be_visible()
                    popup.close()
                    flag = True
                    break
        else:
            break





