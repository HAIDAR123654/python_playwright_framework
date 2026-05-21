from playwright.sync_api import expect
import re

def open_accordion(page, accordion_name, accordion_value, max_retries):

    products_count_on_products_page = page.locator("css=._Omnvo")
    expect(products_count_on_products_page).to_contain_text(re.compile(r".*iphone 15"))
    filtered_products_count_texts = products_count_on_products_page.text_content()
    print("before filtering total count message - ", filtered_products_count_texts)
    match = re.search(r'Showing (\d+) – (\d+) of (\d+) results for "iphone 15"', filtered_products_count_texts)

    for attempt in range(max_retries):
        try:
            accordion_name_locator = page.get_by_text(accordion_name)
            expect(accordion_name_locator).to_be_visible()
            accordion_name_locator.click()
            # verify accordion expanded
            expect(page.get_by_text(accordion_value)).to_be_visible()
            print("Accordion expanded successfully")
            print("accordion checkbox selected -", page.get_by_text(accordion_value).text_content())
            break
        except Exception:
            print(f"Retrying accordion click : Attempt {attempt + 1}")
    else:
        raise Exception(f"{accordion_name} accordion did not expand")

    page.locator("label", has_text=accordion_value).click()
    expect(products_count_on_products_page).not_to_contain_text(match.group(3))
    print("After applying filter totoal count message -", products_count_on_products_page.text_content())