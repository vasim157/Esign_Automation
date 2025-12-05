from selenium.webdriver.common.by import By
from com.Esign.Generic.BaseClass import BaseClass


class LoginPage(BaseClass):

    # ================================
    # LOCATORS
    # ================================
    BUSINESS_EMAIL = (By.CLASS_NAME, "kt-input")
    PASSWORD = (By.ID, "floatingPassword")
    CONTINUE_BTN = (By.NAME, "signin")

    # ================================
    # ACTIONS
    # ================================
    def enter_business_emailLogin(self, email):
        self.type(self.BUSINESS_EMAIL, email)

    def enter_passwordLogin(self, password):
        self.type(self.PASSWORD, password)

    def click_continue(self):
        self.click(self.CONTINUE_BTN)
