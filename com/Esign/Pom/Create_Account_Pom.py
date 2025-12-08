import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.utils.Random_Email_Password import (
    select_random_dropdown_option,
    select_random_checkbox_option,
    select_random_radio_option
)
from com.Esign.Generic.BaseClass import BaseClass


class CreateAccountPage(BaseClass):

    # ================================
    # LOCATORS
    # ================================
    BUSINESS_EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    SIGNIN_EMAIL = (By.NAME, "email")
    SIGNIN_PASSWORD = (By.NAME, "password")
    SignIN = (By.NAME, "signin")
    Continue = (By.NAME, "signin")
    FIRST_NAME = (By.NAME, "firstname")
    LAST_NAME = (By.NAME, "lastname")
    PHONE_NUMBER = (By.NAME, "phone")
    COMPANY = (By.NAME, "organization")
    DROPDOWN_LIST = (By.CSS_SELECTOR, "div.kt-select-display.kt-select")
    DROPDOWN_OPTIONS = "li.kt-select-option"
    CONTINUE_BTN = (By.XPATH, "//button[normalize-space()='Continue']")

    # Locate all radio buttons under the "How did you hear about us?" label
    HEAR_ABOUT_US_RADIOS = (By.CSS_SELECTOR, "input[name='how_did_you_hear_about_us']")
    WHAT_BROUGHT = (By.CSS_SELECTOR, "input[name='what_brought_you']")


    Signup = (By.ID,"userRegisterFormSubmit")
    # let_login = (By.PARTIAL_LINK_TEXT, "Login")
    let_start = (By.PARTIAL_LINK_TEXT, "Get Started")

    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")
    PROFILE_IMAGE_INPUT = (By.ID, "profileImagefirst")
    SET_SAVE_BTN = (By.CSS_SELECTOR, "button.cropped_image_first_time")
    NEXT_STEP = (By.XPATH, "//button[@id='nxt2']")
    save_sign = (By.NAME, "save_signature")
    logout = (By.LINK_TEXT, "Logout")



    #Scroller



    # WHY_CUSTOM_ESIGN_RADIOS = (By.NAME, "why_custom_esignature")
    # ================================
    # ACTIONS
    # ================================
    def __init__(self, driver):
        super().__init__(driver)
        self.test_login = None

    def enter_business_email(self, email):
        self.type(self.BUSINESS_EMAIL, email)

    def enter_password(self, password):
        self.type(self.PASSWORD, password)

    def enter_signin_email(self, email):
        self.type(self.SIGNIN_EMAIL, email)

    def enter_signin_password(self, password):
        self.type(self.SIGNIN_PASSWORD, password)

    def click_SignIN(self):
        self.click(self.SignIN)

    def click_continue(self):
        self.click(self.Continue)

    def enter_business_Firstname(self, name):
        self.type(self.FIRST_NAME, name)

    def enter_business_Lastname(self, name):
        self.type(self.LAST_NAME, name)

    def enter_phone_number(self, number):
        self.type(self.PHONE_NUMBER, number)

    def enter_company(self, company):
        self.type(self.COMPANY, company)

    def select_industry(self):
        dropdowns = self.driver.find_elements(*self.DROPDOWN_LIST)
        return select_random_dropdown_option(self.driver, dropdowns[0], self.DROPDOWN_OPTIONS)

    def select_company_size(self):
        dropdowns = self.driver.find_elements(*self.DROPDOWN_LIST)
        return select_random_dropdown_option(self.driver, dropdowns[1], self.DROPDOWN_OPTIONS)

    def select_job_title(self):
        dropdowns = self.driver.find_elements(*self.DROPDOWN_LIST)
        return select_random_dropdown_option(self.driver, dropdowns[2], self.DROPDOWN_OPTIONS)

        # Checkbox

    def select_random_company_size_checkbox(self):
        return select_random_checkbox_option(self.driver)

        # Radio

    def select_random_job_title_radio(self):
        return select_random_radio_option(self.driver)

    def click_continue1(self):
        btn = self.driver.find_element(*self.CONTINUE_BTN)
        self.driver.execute_script("arguments[0].click();", btn)

    def select_member(self):
        dropdowns = self.driver.find_elements(*self.DROPDOWN_LIST)
        return select_random_dropdown_option(self.driver, dropdowns[3], self.DROPDOWN_OPTIONS)

    def select_email(self):
        dropdowns = self.driver.find_elements(*self.DROPDOWN_LIST)
        return select_random_dropdown_option(self.driver, dropdowns[4], self.DROPDOWN_OPTIONS)

        # RADIO SELECTION METHODS
        # ================================

    def select_hear_about_us(self):
        # Get all radio input elements
        radios = self.driver.find_elements(*self.HEAR_ABOUT_US_RADIOS)

        # Select a random radio
        selected_radio = random.choice(radios)

        # Get its ID
        radio_id = selected_radio.get_attribute("id")

        # Click the label associated with this radio (because radio is hidden)
        label_xpath = f"//label[@for='{radio_id}']"
        label = self.driver.find_element(By.XPATH, label_xpath)
        label.click()

        # Print selected option text
        print("Selected (Group 1):", label.text)

        return label.text

    def select_what_brought_you(self):
        # Get all checkbox inputs
        options = self.driver.find_elements(By.XPATH, "//input[@name='what_brought_you[]']")

        # Randomly select one checkbox
        selected_option = random.choice(options)

        # Extract ID of the selected checkbox
        option_id = selected_option.get_attribute("id")

        # Click the associated label (since input is hidden)
        label = self.driver.find_element(By.XPATH, f"//label[@for='{option_id}']")
        label.click()

        print("Selected option:", label.text)

        return label.text

    def signup(self):
        self.click(self.Signup)

    # def login(self):
    #     self.click(self.let_login)

    def start(self):
        self.click(self.let_start)

    def upload_file(self, file_path):
        """
        Uploads a file from the local machine.

        :param file_path: Full path of the file to upload
        """
        # Find the hidden file input
        file_input = self.driver.find_element(*self.FILE_INPUT)

        # Send the file path
        file_input.send_keys(file_path)

        print(f"✅ File uploaded: {file_path}")

    def upload_file1(self, file_path):
        """
        Uploads a file from the local machine.

        :param file_path: Full path of the file to upload
        """
        # Find the hidden file input
        file_input = self.driver.find_element(*self.PROFILE_IMAGE_INPUT)

        # Send the file path
        file_input.send_keys(file_path)

        print(f"✅ File uploaded: {file_path}")

    def set(self):
        self.click(self.SET_SAVE_BTN)

    def next(self):
        self.click(self.NEXT_STEP)

    def save1(self):
        self.click(self.save_sign)

    def logout_user(self):
        self.click(self.logout)


