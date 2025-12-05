import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from com.Esign.Generic.BaseClass import BaseClass


class signature_edit(BaseClass):

# LOCATOR----------------------------------
    MORE_ICON = (By.CSS_SELECTOR, "i.icon-more[data-kt-collapse='#myDIV3436']")
    EDIT_BUTTON = (By.CSS_SELECTOR, "a.kt-btn.kt-btn-outline.kt-btn-icon[href*='/edit']")
    SELECT_RANDOM_LAYOUT = (By.CSS_SELECTOR, "span.layout_id")
    INFO_STYLE_TAB = (By.CSS_SELECTOR, "div.group[data-kt-tab-toggle='#infostyle']")
    UPDATE_FULL_NAME = (By.NAME,"signature_firstname")
    UPDATE_SUB_TITLE = (By.NAME,"signature_jobtitle")
    UPDATE_COMPANY = (By.NAME,"signature_company")
    UPDATE_EMAIL = (By.CSS_SELECTOR, "input[name='custom_field[]'][data-class='layout_email1']")
    UPDATE_NUMBER = (By.CSS_SELECTOR, "input[name='custom_field[]'][data-class='layout_phone1']")


    # ----------- GROUPED LOCATORS -----------
    FULLNAME_STYLE = {
    "italic": (By.ID, "italic-icon-f"),
    "bold": (By.ID, "bold-icon-f"),
    "color": (By.ID, "exampleColorInput"),
    "fontsize": (By.NAME, "signature_firstname_fontsize")
    }

    LABEL_TEXT = (By.XPATH, "//div[span[text()='Label Text']]")
    # ================================
    # ACTIONS
    # ================================


    def click_icon_signature(self):
        self.click(self.MORE_ICON)

    def edit_sign(self):
        self.click(self.EDIT_BUTTON)


    def select_layout(self):
        """Select a random permission option"""

        # Get all layout <span> elements
        permissions = self.driver.find_elements(*self.SELECT_RANDOM_LAYOUT)

        # Choose one random layout
        random_permission = random.choice(permissions)

        # Scroll into view (optional, if needed)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", random_permission)

        # Click the layout
        random_permission.click()

        print("Selected Permission")
        return random_permission

    def click_info(self):
        self.click(self.INFO_STYLE_TAB)

    def enter_fullname(self, FullName):
        element = self.driver.find_element(By.NAME, "signature_firstname")
        element.clear()
        element.send_keys(FullName)

    def enter_subtitle(self, subtitle):
        element = self.driver.find_element(By.NAME, "signature_jobtitle")
        element.clear()
        element.send_keys(subtitle)

    def enter_company_name(self, company):
        element = self.driver.find_element(By.NAME, "signature_company")
        element.clear()
        element.send_keys(company)

    def enter_email1(self, email):
        element = self.driver.find_element(By.CSS_SELECTOR, "input[name='custom_field[]'][data-class='layout_email1']")
        element.clear()
        element.send_keys(email)

    def enter_phone1(self, phone):
        element = self.driver.find_element(By.CSS_SELECTOR, "input[name='custom_field[]'][data-class='layout_phone1']")
        element.clear()
        element.send_keys(phone)

    def random_toggle_italic_bold(self):
        try:
            # Find ALL italic and ALL bold icons
            italic_buttons = self.driver.find_elements(By.XPATH, "//input[contains(@id,'italic')]")
            bold_buttons = self.driver.find_elements(By.XPATH, "//input[contains(@id,'bold')]")

            # Combine in one list
            all_buttons = italic_buttons + bold_buttons

            if not all_buttons:
                print("No italic/bold buttons found")
                return

            # Pick random
            btn = random.choice(all_buttons)

            # Click the visible <span> next to it
            span_to_click = btn.find_element(By.XPATH, "./following-sibling::span[1]")
            self.driver.execute_script("arguments[0].click();", span_to_click)

            print("Clicked:", btn.get_attribute("id"))

        except Exception as e:
            print("Error clicking italic/bold:", e)


# ------------------------------
# RANDOM COLOR PICKER
# ------------------------------
    def random_color(self):
        try:
            # Find all color pickers
            color_pickers = self.driver.find_elements(By.XPATH, "//input[@type='color']")

            if not color_pickers:
                print("No color pickers found")
                return

            picker = random.choice(color_pickers)

            random_color = random.choice(["#FF0000", "#00FF00", "#0000FF", "#FFA500"])

            self.driver.execute_script("arguments[0].value = arguments[1]", picker, random_color)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('input'))", picker)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", picker)

            print("Applied color:", random_color)

        except Exception as e:
            print("Error applying color:", e)


# ------------------------------
# RANDOM FONT SIZE (Select2 dropdown)
# ------------------------------
    def random_font_size(self):
        try:
            # All visible select2 dropdowns
            dropdowns = self.driver.find_elements(By.XPATH,
                                              "//span[contains(@class,'select2-selection--single')]"
                                              )

            if not dropdowns:
                print("No font size dropdowns found")
                return

            # Choose one dropdown
            dropdown = random.choice(dropdowns)
            dropdown.click()

            # Wait for list
            options = self.wait.until(
                EC.presence_of_all_elements_located(
                    (By.XPATH, "//li[contains(@class,'select2-results__option')]")
                )
            )

            # Random selection
            random.choice(options).click()

            print("Random font size applied")

        except Exception as e:
            print("Error applying font size:", e)


    # # ------------------------------
    # # RANDOM ITALIC / BOLD TOGGLE
    # # ------------------------------
    # def random_toggle_italic_bold(self):
    #     try:
    #         italic_buttons = self.driver.find_elements(By.XPATH, "//input[contains(@id,'italic')]")
    #         bold_buttons = self.driver.find_elements(By.XPATH, "//input[contains(@id,'bold')]")
    #         all_buttons = italic_buttons + bold_buttons
    #
    #         if not all_buttons:
    #             print("No italic/bold buttons found")
    #             return
    #
    #         btn = random.choice(all_buttons)
    #         span_to_click = btn.find_element(By.XPATH, "./following-sibling::span[1]")
    #         self.driver.execute_script("arguments[0].click();", span_to_click)
    #
    #         print("Clicked:", btn.get_attribute("id"))
    #
    #     except Exception as e:
    #         print("Error clicking italic/bold:", e)
    #
    # # ------------------------------
    # # RANDOM COLOR PICKER
    # # ------------------------------
    # def random_color(self):
    #     try:
    #         color_pickers = self.driver.find_elements(By.XPATH, "//input[@type='color']")
    #         if not color_pickers:
    #             print("No color pickers found")
    #             return
    #
    #         picker = random.choice(color_pickers)
    #         random_color = random.choice(["#FF0000", "#00FF00", "#0000FF", "#FFA500"])
    #
    #         self.driver.execute_script("arguments[0].value = arguments[1]", picker, random_color)
    #         self.driver.execute_script("arguments[0].dispatchEvent(new Event('input'))", picker)
    #         self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", picker)
    #
    #         print("Applied color:", random_color)
    #
    #     except Exception as e:
    #         print("Error applying color:", e)
    #
    # # ------------------------------
    # # RANDOM FONT SIZE
    # # ------------------------------
    # def random_font_size(self):
    #     try:
    #         dropdowns = self.driver.find_elements(By.XPATH,
    #                                              "//span[contains(@class,'select2-selection--single')]")
    #         if not dropdowns:
    #             print("No font size dropdowns found")
    #             return
    #
    #         dropdown = random.choice(dropdowns)
    #         dropdown.click()
    #
    #         options = self.wait.until(
    #             EC.presence_of_all_elements_located(
    #                 (By.XPATH, "//li[contains(@class,'select2-results__option')]")
    #             )
    #         )
    #         random.choice(options).click()
    #         print("Random font size applied")
    #
    #     except Exception as e:
    #         print("Error applying font size:", e)

    # ------------------------------
    # APPLY ALL STYLES
    # ------------------------------
    def apply_random_style(self):
        try:
            self.random_toggle_italic_bold()
            self.random_color()
            self.random_font_size()
            print("All styles applied successfully")
        except Exception as e:
            print("Error applying style:", e)

    def label(self,text):
        self.type(self.LABEL_TEXT,text)


