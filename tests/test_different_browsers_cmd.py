import pytest
from playwright.sync_api import expect
import re
from utils.flipkart_filter import open_accordion
from utils.pagination_clicks import pagination_clicks


@pytest.mark.sanity
def test_same_test_on_different_browsers(page, browser):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.get_by_role("button", name="Popup Windows").click()
    page.wait_for_timeout(3000)
    print("this test got executed successfully on", browser)

@pytest.mark.sanity
def test_flipkart_total_products(page):
    page.goto("https://www.flipkart.com/")
    page.get_by_role("button", name="✕").click()
    page.get_by_placeholder("Search for Products, Brands and More").first.fill("iphone")

    autosuggested_locator = page.locator("css=li.Swx5kP")
    expect(autosuggested_locator.first).to_contain_text("iphone")
    autosuggested_items = autosuggested_locator.all()

    for autosuggested_item in autosuggested_items:
        if autosuggested_item.text_content() == "iphone 15in Mobiles":
            autosuggested_item.click()
            break

    footer_locator = page.locator("span").filter(has_text=re.compile(r"Page \d+ of \d+"))

    while True:
        footer_text = footer_locator.text_content()
        print(footer_text)

        for product_on_products_page in page.locator("css=.RG5Slk").all():
            print(product_on_products_page.text_content())

        # extract current page and total page
        match = re.search(r"Page (\d+) of (\d+)", footer_text)

        current_page = int(match.group(1))
        total_page = int(match.group(2))

        if current_page == total_page:
            print("Reached last page")
            break

        # click next button
        page.get_by_text("Next", exact=True).click()
        expect(footer_locator).not_to_have_text(footer_text)

        page.wait_for_load_state("networkidle")

@pytest.mark.sanity
def test_flipkart_filters(page):
    my_page, s = page
    my_page.goto("https://www.flipkart.com/")
    my_page.get_by_role("button", name="✕").click()
    my_page.get_by_placeholder("Search for Products, Brands and More").first.fill("iphone")

    autosuggested_locator = my_page.locator("css=li.Swx5kP")
    expect(autosuggested_locator.first).to_contain_text("iphone")
    autosuggested_items = autosuggested_locator.all()

    for autosuggested_item in autosuggested_items:
        if autosuggested_item.text_content() == "iphone 15in Mobiles":
            autosuggested_item.click()
            break

    open_accordion(my_page, "Internal Storage", "64 - 127.9 GB", 3)
    pagination_clicks(my_page)
    open_accordion(my_page, "Battery Capacity", "2000 - 2999 mAh", 3)
    pagination_clicks(my_page)



















