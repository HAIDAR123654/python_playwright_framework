import openpyxl
import pytest

workbook = openpyxl.load_workbook("../test_data/login.xlsx")
sheet = workbook.active

login_data = []

for row in sheet.iter_rows(min_row=2, values_only=True):
    emails, passwords, validitys = row
    login_data.append((str(emails or ""), str(passwords or ""), str(validitys or "")))
print(login_data)


@pytest.mark.parametrize("email, password, validity", login_data)
def test_read_excel(email, password, validity):
    print("\n", email, password, validity)

