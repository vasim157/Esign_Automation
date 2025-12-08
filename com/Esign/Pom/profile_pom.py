import random
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.utils.Random_Email_Password import (
    select_random_dropdown_option,
    select_random_checkbox_option,
    select_random_radio_option
)
from com.Esign.Generic.BaseClass import BaseClass


class profile(BaseClass):


    # Locators
    profile_icon = (By.CSS_SELECTOR, "div[data-kt-dropdown-trigger='click']")
    my_account = (By.XPATH, "//a[contains(@class,'kt-dropdown-menu-link') and contains(normalize-space(),'My Account Settings')]")
    Edit_profile = (By.PARTIAL_LINK_TEXT,"Edit Profile")
    Set_Save_profile = (By.XPATH, "//button[contains(text(), 'Set') and contains(text(), 'Save')]")

    FIRST_NAME1 = (By.NAME, "firstname")
    LAST_NAME1 = (By.NAME, "lastname")
    Save_profile = (By.XPATH, "//button[@type='button' and text()='Save Changes']")
    # Change_password = (By.XPATH, "//a[text()='Change Password']")

    # #----------------------------------------------------------------
    # #Chnage Password
    # Current_password = (By.NAME, "user_current_password")
    # New_password = (By.NAME, "user_password")
    # Confirm_password = (By.NAME, "user_cpassword")
    # Update_password = (By.XPATH, "//button[@type='submit' and text()='Update Password']")

    # ================================
    # ACTIONS
    # ================================
    def __init__(self, driver):
        super().__init__(driver)
        self.test_login = None

    def click_profile(self):
        self.click(self.profile_icon)

    def click_account(self):
        self.click(self.my_account)

    def click_edit_profile(self):
        self.click(self.Edit_profile)

    def click_set_save_profile(self):
        self.click(self.Set_Save_profile)

    def enter_business_Firstname1(self, FirstName):
        element = self.wait_visible(self.FIRST_NAME1)
        element.clear()
        element.send_keys(FirstName)
        # return self.wait.until(EC.visibility_of_element_located(FirstName))
        # element = self.driver.find_element(By.NAME, "firstname")
        # element.clear()
        # element.send_keys(FirstName)

    def enter_business_Lastname2(self, LastName):
        element = self.wait_visible(self.LAST_NAME1)
        element.clear()
        element.send_keys(LastName)

    def click_save_profile(self):
        self.wait_visible(self.Save_profile).click()

    # def change_password(self):
    #     self.click(self.Change_password)
    #
    # def enter_current_password(self, current_password):
    #     field = self.wait.until(EC.visibility_of_element_located(self.Current_password))
    #     field.clear()
    #     field.send_keys(current_password)
    #
    # def enter_new_password(self, new_password):
    #     field = self.wait.until(EC.visibility_of_element_located(self.New_password))
    #     field.clear()
    #     field.send_keys(new_password)
    #
    # def enter_confirm_password(self, confirm_password):
    #     field = self.wait.until(EC.visibility_of_element_located(self.Confirm_password))
    #     field.clear()
    #     field.send_keys(confirm_password)
    #
    # def Updatepassword(self):
    #     self.click(self.Update_password)

