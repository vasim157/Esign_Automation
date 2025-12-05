import os
import openpyxl
from openpyxl import Workbook, load_workbook
from com.Esign.utils.Random_Email_Password import generate_random_email, generate_random_password


EXCEL_FILE = "../Data/user_credentials.xlsx"

def create_excel_file(filename=EXCEL_FILE):
    """Create a new Excel file with headers."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Credentials"
    sheet["A1"] = "Email"
    sheet["B1"] = "Password"
    workbook.save(filename)
    print("Excel Created Successfully!")

def add_user(email=None, password=None, filename=EXCEL_FILE):
    """Add a new user to Excel."""
    if email is None:
        email = generate_random_email()
    if password is None:
        password = generate_random_password()

    if not os.path.exists(filename):
        create_excel_file(filename)

    workbook = load_workbook(filename)
    sheet = workbook["Credentials"]

    # Check if email already exists
    for row in range(2, sheet.max_row + 1):
        if sheet[f"A{row}"].value == email:
            print(f"Email {email} already exists! Generating a new one...")
            email = generate_random_email()
            password = generate_random_password()
            break

    # Find next empty row
    next_row = sheet.max_row + 1
    sheet[f"A{next_row}"] = email
    sheet[f"B{next_row}"] = password

    workbook.save(filename)
    print("User added successfully!")
    print("Email:", email)
    print("Password:", password)
    return email, password

def read_credentials(filename=EXCEL_FILE):
    """Read all credentials from Excel."""
    if not os.path.exists(filename):
        print("Excel not found → creating new...")
        create_excel_file(filename)
        return []

    try:
        workbook = load_workbook(filename)
        sheet = workbook["Credentials"]
        credentials = []
        for row in range(2, sheet.max_row + 1):
            email = sheet[f"A{row}"].value
            password = sheet[f"B{row}"].value
            credentials.append((email, password))
        return credentials
    except Exception as e:
        print("Excel corrupted → creating new...", e)
        create_excel_file(filename)
        return []


def get_last_credentials(excel_path):
    wb = openpyxl.load_workbook(excel_path)
    sheet = wb.active

    last_row = sheet.max_row
    last_email = sheet.cell(last_row, 1).value
    last_password = sheet.cell(last_row, 2).value

    return last_email, last_password
