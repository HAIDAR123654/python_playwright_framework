import asyncio
from playwright.async_api import async_playwright

async def run_test(browser_name):
    async with async_playwright() as p:
        browser = await getattr(p, browser_name).launch(headless=False, args=["--start-maximized"])
        context = await browser.new_context(noViewport=True)
        page = await context.new_page()
        await page.goto("https://www.google.com")
        print(f"Running on: {browser_name}")
        await page.get_by_role("combobox", name="Search").fill("Playwright Python")
        await page.wait_for_timeout(3000)
        await browser.close()

async def main():

    # Create parallel tasks
    tasks = [run_test("chromium"),run_test("firefox"),run_test("webkit")]

    # Run all tasks simultaneously
    await asyncio.gather(*tasks)

# Start async execution
asyncio.run(main())