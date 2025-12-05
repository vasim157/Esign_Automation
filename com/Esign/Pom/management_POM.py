import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.Generic.BaseClass import BaseClass


class addsubuser(BaseClass):

    #LOCATOR----------------------------------
    my_account = (By.XPATH,
                  "//a[contains(@class,'kt-dropdown-menu-link') and contains(normalize-space(),'My Account Settings')]")
    click_user_management = (By.XPATH, "//a[contains(text(), 'User') and contains(text(), 'Management')]")
    user_add = (By.ID,"addUserButton")
    add_email = (By.XPATH, "//input[@name='email' and @placeholder='Email' and contains(@class, 'kt-input')]")
    PERMISSION_LABEL = (By.CSS_SELECTOR, "input.permission-checkbox")
    INVITE_USER = (By.XPATH, "//button[@type='submit' and @value='invite']")

    # ================================
    # ACTIONS
    # ================================
    def __init__(self, driver):
        super().__init__(driver)
        self.test_login = None

    def click_user(self):
       self.click(self.click_user_management)

    def click_to_add_user(self):
        self.click(self.user_add)

    def new_user_email(self, email):  # <-- FIXED
        self.driver.find_element(*self.add_email).send_keys(email)

    def select_random_permission(self):
            """Select a random permission option"""

            # Get all checkbox <input> elements
            permissions = self.driver.find_elements(*self.PERMISSION_LABEL)

            # Choose one random checkbox
            random_permission = random.choice(permissions)

            # Get its ID
            permission_id = random_permission.get_attribute("id")

            # Click label (input is hidden)
            label_xpath = f"//label[@for='{permission_id}']"
            label = self.driver.find_element(By.XPATH, label_xpath)
            label.click()

            print("Selected Permission:", label.text)
            return label.text

    def click_invite(self):
        self.click(self.INVITE_USER)

