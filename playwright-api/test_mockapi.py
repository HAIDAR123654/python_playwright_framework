from playwright.sync_api import sync_playwright, Page, Route, expect, Cookie

def test_mock_the_fruit_api(page: Page):
    def handle(route: Route):
        json = [{"name": "Strawberry_test", "id": 21}]
        # fulfill the route with the mock data
        route.fulfill(json=json)
    # Intercept the route to the fruit API
    page.route("*/**/api/v1/fruits", handle)
    # Go to the page
    page.goto("https://demo.playwright.dev/api-mocking")
    # Assert that the Strawberry fruit is visible
    expect(page.get_by_text("Strawberry")).to_be_visible()

import json
def test_orange_hrm_mock_api(playwright, page: Page):
    browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
    page = browser.new_context(no_viewport=True).new_page()
    def handle(route: Route):
        json_data = {
        "data":[
        {
            "subunit": {
                "id":900,
                "name":"Sales & Marketing my data"
            },
            "count":1
        },
        {
            "subunit":{
                "id":100,
                "name":"Client Services my data"
            },
            "count":1
        }
        ],
        "meta":{
        "otherEmployeeCount":0,
        "unassignedEmployeeCount":209,
        "totalSubunitCount":2
        },
        "rels":[]
        }
        route.fulfill(json=json_data)

    page.route("https://opensource-demo.orangehrmlive.com/web/index.php/api/v2/dashboard/employees/subunit", handle)
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()



