import random
import string
import time

import openpyxl
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


EXCEL_PATH = "../Data/user_credentials.xlsx"

# Function to create a random email
def generate_random_email():
    name = ''.join(random.choice(string.ascii_lowercase) for _ in range(8))

    # Domain (can add more later)
    domain = "mailinator.com"

    return f"{name}@{domain}"


# Function to create a random password
def generate_random_password():
    letters_part = ''.join(random.choice(string.ascii_letters) for _ in range(4))
    numbers_part = ''.join(random.choice(string.digits) for _ in range(4))

    # Example format: AbCd@1234
    return f"{letters_part}@{numbers_part}"


def generate_random_user():
    # Random First and Last Name
    first_names = ["John", "Emma", "Liam", "Olivia", "Noah", "Ava", "Sophia", "Ethan"]
    last_names = ["Smith", "Johnson", "Brown", "Williams", "Jones", "Garcia", "Miller", "Davis"]

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    # Random Phone Number (10 digits, starting with 9/8/7/6)
    first_digit = random.choice(['9', '8', '7', '6'])
    remaining_digits = ''.join([str(random.randint(0, 9)) for _ in range(9)])
    phone = first_digit + remaining_digits

    # Random Company Name
    companies = ["TechSolutions", "GlobalCorp", "InnovateX", "BrightSoft", "NextGen", "AlphaSystems"]
    company = random.choice(companies)



    return first_name, last_name, phone, company

def generate_random_phone():

    # Random Phone Number (10 digits, starting with 9/8/7/6)
    first_digit = random.choice(['9', '8', '7', '6'])
    remaining_digits = ''.join([str(random.randint(0, 9)) for _ in range(9)])
    phone = first_digit + remaining_digits

    return phone

def select_random_dropdown_option(driver, dropdown_element, option_css_selector):
    """
    Generic function to select a random option from any KT-Select / custom dropdown.
    """

    wait = WebDriverWait(driver, 10)

    # STEP 1 → Scroll & Click dropdown
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdown_element)
    driver.execute_script("arguments[0].click();", dropdown_element)

    time.sleep(0.4)  # allow animation

    # STEP 2 → collect all options
    all_options = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, option_css_selector))
    )

    # STEP 3 → Filter visible + not disabled
    options = [
        opt for opt in all_options
        if opt.is_displayed() and "disabled" not in opt.get_attribute("class")
    ]

    if not options:
        raise Exception("No selectable dropdown options found!")

    # STEP 4 → Select RANDOM option
    selected_option = random.choice(options)

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", selected_option)
    driver.execute_script("arguments[0].click();", selected_option)

    return selected_option.text.strip()
# def select_random_dropdown_option(driver, dropdown_element, option_css_selector):
#     """
#     Select a random option from a custom dropdown.
#     """
#
#     wait = WebDriverWait(driver, 10)
#
#     # Step 1: Click the dropdown to open it
#     driver.execute_script("arguments[0].scrollIntoView(true);", dropdown_element)
#     driver.execute_script("arguments[0].click();", dropdown_element)
#
#     time.sleep(0.5)  # allow dropdown animation
#
#     # Step 2: Get all options inside the panel
#     all_options = wait.until(
#         EC.presence_of_all_elements_located((By.CSS_SELECTOR, option_css_selector))
#     )
#
#     # Visible + not disabled
#     options = [
#         opt for opt in all_options
#         if opt.is_displayed() and "disabled" not in opt.get_attribute("class")
#     ]
#
#     if not options:
#         raise Exception("No selectable options found!")
#
#     random_option = random.choice(options)
#
#     # Step 4: Click using JS
#     driver.execute_script("arguments[0].scrollIntoView(true);", random_option)
#     driver.execute_script("arguments[0].click();", random_option)
#
#     return random_option.text

def select_random_radio_option(driver, radio_class_name):
    """
    Selects one random radio option from a given group.
    """
    radios = driver.find_elements(By.CSS_SELECTOR, f"input.{radio_class_name}")

    if not radios:
        raise Exception(f"No radio buttons found for class: {radio_class_name}")

    selected = random.choice(radios)

    driver.execute_script("arguments[0].click();", selected)

    label = driver.find_element(
        By.CSS_SELECTOR, f"label[for='{selected.get_attribute('id')}']"
    )

    return label.text


def select_random_checkbox_option(driver, checkbox_class_name):
    """
    Selects one random checkbox from the group.
    """
    checkboxes = driver.find_elements(By.CSS_SELECTOR, f"input.{checkbox_class_name}")

    if not checkboxes:
        raise Exception(f"No checkboxes found for class: {checkbox_class_name}")

    selected = random.choice(checkboxes)

    driver.execute_script("arguments[0].click();", selected)

    label = driver.find_element(
        By.CSS_SELECTOR, f"label[for='{selected.get_attribute('id')}']"
    )

    return label.text

def update_password_in_excel(email, new_password):
    wb = openpyxl.load_workbook(EXCEL_PATH)
    sheet = wb.active

    for row in sheet.iter_rows(min_row=2):
        if row[0].value == email:       # Column A = Email
            row[1].value = new_password # Column B = Password
            break

    wb.save(EXCEL_PATH)
    wb.close()


