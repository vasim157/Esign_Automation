from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.Generic.BaseClass import BaseClass


class Change(BaseClass):

    #LOCATOR----------------------------------
    my_account = (By.XPATH,
                  "//a[contains(@class,'kt-dropdown-menu-link') and contains(normalize-space(),'My Account Settings')]")
    CHANGE_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Change') and contains(text(), 'Password')]")

    #----------------------------------------------------------------
    #Chnage Password
    Current_password = (By.NAME, "current_password")
    New_password = (By.NAME, "password")
    Confirm_password = (By.NAME, "password_confirmation")
    Update_password = (By.XPATH, "//button[@type='button' and text()='Update Password']")

    # ================================
    # ACTIONS
    # ================================
    def __init__(self, driver):
        super().__init__(driver)
        self.test_login = None

    def click_account(self):
        self.click(self.my_account)

    def click_change_password(self):
        self.click(self.CHANGE_PASSWORD_LINK)

    def enter_current_password(self, current_password):
        field = self.wait.until(EC.visibility_of_element_located(self.Current_password))
        field.clear()
        field.send_keys(current_password)

    def enter_new_password(self, new_password):
        field = self.wait.until(EC.visibility_of_element_located(self.New_password))
        field.clear()
        field.send_keys(new_password)

    def enter_confirm_password(self, confirm_password):
        field = self.wait.until(EC.visibility_of_element_located(self.Confirm_password))
        field.clear()
        field.send_keys(confirm_password)

    def Updatepassword(self):
        self.click(self.Update_password)


