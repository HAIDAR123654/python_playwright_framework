import re

from playwright.sync_api import expect

def pagination_clicks(page):
    try:
        footer_locator = page.locator("span").filter(has_text=re.compile(r"Page \d+ of \d+"))
        while True:
            footer_text = footer_locator.text_content(timeout=3000)
            print("New refressed footer pages pegination message -", footer_text)

            for product_on_products_page in page.locator("css=.RG5Slk").all():
                print(product_on_products_page.text_content())

            # extract current page and total page
            match1 = re.search(r"Page (\d+) of (\d+)", footer_text)

            current_page = int(match1.group(1))
            total_page = int(match1.group(2))
            print("Current page - ", current_page)
            print("Total pages - ", total_page)

            if current_page == total_page:
                print("Reached last page")
                break

            # click next button
            page.get_by_text("Next", exact=True).click()
            expect(footer_locator).not_to_have_text(footer_text)
            page.wait_for_load_state("networkidle")

    except Exception:
        for product_on_products_page in page.locator("css=.RG5Slk").all():
            print(product_on_products_page.text_content())
