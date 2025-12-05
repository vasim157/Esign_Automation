from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.Generic.BaseClass import BaseClass


class signature(BaseClass):

    # LOCATOR----------------------------------
    USE_SIGNATURE_BTN = (By.CSS_SELECTOR, "a.kt-badge[href*='signature/use']")
    COPY_SIGNATURE_BTN = (By.CSS_SELECTOR, "a.kt-btn.kt-btn-primary[onclick*='CopyToClipboard']")

    # ================================
    # ACTIONS
    # ================================

    def copy_signature(self):
        self.click(self.USE_SIGNATURE_BTN)

    def copy(self):
        self.click(self.COPY_SIGNATURE_BTN)