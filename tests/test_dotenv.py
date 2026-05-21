import pytest
from utils.dotenv import BASE_URL, USERNAME_, PASSWORD, BROWSER

@pytest.mark.skip(reason="not implemented")
@pytest.mark.CLI
def test_dotenv():
    print(BASE_URL)
    print(USERNAME_)
    print(PASSWORD)
    print(BROWSER)
