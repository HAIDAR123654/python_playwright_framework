import pytest

@pytest.mark.sanity
def test_file_uploads(page):
    my_page, s = page
    my_page.goto("https://the-internet.herokuapp.com/upload?utm_source=chatgpt.com")
    with my_page.expect_file_chooser() as fc_info:
        my_page.get_by_role("button", name="Choose File").click()

    my_page.wait_for_timeout(3000)

    file_chooser = fc_info.value
    file_chooser.set_files("../test_data/sample.txt")
    my_page.wait_for_timeout(3000)
