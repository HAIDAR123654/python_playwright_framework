import pytest

@pytest.mark.skip(reason="not implemented")
@pytest.mark.CLI
def test_parameterized_fixture(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.get_by_role("button", name="Popup Windows").click()
    page.wait_for_timeout(3000)
