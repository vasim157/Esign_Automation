import time

import pyperclip
from selenium.webdriver.common.by import By


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# class MailinatorPage:
#     def __init__(self, driver, wait: WebDriverWait):
#         self.driver = driver
#         self.wait = wait
#
#     def open_mailinator(self, email):
#         self.driver.switch_to.new_window('tab')
#         self.driver.get("https://www.mailinator.com/")
#         self.wait.until(EC.visibility_of_element_located((By.ID, "search"))).send_keys(email)
#         self.driver.find_element(By.XPATH, "//button[@onclick=\"changeInbox('search'); return false;\"]").click()
#         print("Mailinator opened for:", email)
#
#     def get_otp(self):
#         otp_mail = self.wait.until(
#             EC.visibility_of_element_located((By.XPATH, "//tr[contains(@class,'ng-scope')]"))
#         )
#         otp_mail.click()
#         print("OTP email opened!")
#
#         self.driver.switch_to.frame("html_msg_body")
#         otp_text = WebDriverWait(self.driver, 20).until(
#             EC.visibility_of_element_located(
#                 (By.XPATH, "//*[contains(text(),'OTP') or contains(text(),'otp')]")
#             )
#         ).text
#         self.driver.switch_to.default_content()
#         otp = "".join(filter(str.isdigit, otp_text))
#         print("OTP Found:", otp)
#         return otp

# class MailinatorPage:
#     def __init__(self, driver, wait: WebDriverWait):
#         self.driver = driver
#         self.wait = wait
#
#     def open_mailinator(self, email):
#         # Open a new tab
#         self.driver.switch_to.new_window('tab')
#         self.driver.get("https://www.mailinator.com/")
#
#         # Enter the correct inbox
#         search_box = self.wait.until(EC.visibility_of_element_located((By.ID, "search")))
#         search_box.clear()
#         search_box.send_keys(email)
#
#         self.driver.find_element(By.XPATH, "//button[@onclick=\"changeInbox('search'); return false;\"]").click()
#         print("Mailinator opened for:", email)
#
#         # Wait a little to let inbox load
#         time.sleep(3)
#
#     def get_otp(self, max_wait=60):
#         """
#         Waits for OTP email to appear and returns the OTP digits.
#         max_wait: maximum seconds to wait for the email
#         """
#         print("Waiting for OTP email...")
#
#         start_time = time.time()
#         otp_mail = None
#
#         while time.time() - start_time < max_wait:
#             try:
#                 # Look for the OTP email row
#                 otp_mail = self.driver.find_element(By.XPATH, "//tr[contains(@class,'ng-scope')]//td[contains(text(),'OTP')]")
#                 if otp_mail:
#                     otp_mail.click()
#                     print("OTP email opened!")
#                     break
#             except:
#                 # Email not yet arrived, wait and retry
#                 time.sleep(2)
#                 self.driver.refresh()
#
#         if not otp_mail:
#             raise Exception(f"OTP email not received in {max_wait} seconds")
#
#         # Switch to email frame to read content
#         self.driver.switch_to.frame("html_msg_body")
#         otp_text_element = WebDriverWait(self.driver, 20).until(
#             EC.visibility_of_element_located(
#                 (By.XPATH, "//*[contains(text(),'OTP') or contains(text(),'otp')]")
#             )
#         )
#         otp_text = otp_text_element.text
#         self.driver.switch_to.default_content()
#
#         # Extract digits only
#         otp = "".join(filter(str.isdigit, otp_text))
#         print("OTP Found:", otp)
#         return otp
class MailinatorPage:
    def __init__(self, driver, wait: WebDriverWait):
        self.driver = driver
        self.wait = wait
        self.main_tab = None   # store current tab

    def open_mailinator(self, email):
        # Save current tab
        self.main_tab = self.driver.current_window_handle

        # Open new tab
        self.driver.switch_to.new_window('tab')
        self.driver.get("https://www.mailinator.com/")

        # Enter inbox
        search_box = self.wait.until(EC.visibility_of_element_located((By.ID, "search")))
        search_box.clear()
        search_box.send_keys(email)

        self.driver.find_element(By.XPATH, "//button[@onclick=\"changeInbox('search'); return false;\"]").click()
        print("Mailinator opened for:", email)

        time.sleep(3)

    # def get_otp(self, max_wait=60):
    #     import re
    #
    #     print("Waiting for OTP email...")
    #
    #     start_time = time.time()
    #
    #     # STEP 1: WAIT FOR FIRST EMAIL
    #     while time.time() - start_time < max_wait:
    #         try:
    #             first_email = self.wait.until(
    #                 EC.presence_of_element_located(
    #                     (By.XPATH, "//table[contains(@class,'table-striped')]//tr[1]")
    #                 )
    #             )
    #             first_email.click()
    #             print("Email opened!")
    #             break
    #         except Exception as e:
    #             print("Email not arrived yet, refreshing... | Error:", e)
    #             time.sleep(2)
    #             self.driver.refresh()
    #
    #     # STEP 2: SWITCH TO EMAIL IFRAME
    #     self.wait.until(
    #         EC.frame_to_be_available_and_switch_to_it((By.ID, "html_msg_body"))
    #     )
    #     print("Switched to iframe!")
    #
    #     # STEP 3: GET FULL BODY TEXT
    #     body_text = self.wait.until(
    #         EC.presence_of_element_located((By.TAG_NAME, "body"))
    #     ).text
    #     print("Email body text:", body_text)
    #
    #     # STEP 4: EXTRACT OTP DIGITS USING REGEX
    #     # Finds first 6-digit number in the email
    #     otp_match = re.search(r'\b\d{6}\b', body_text)
    #     if not otp_match:
    #         raise Exception("OTP not found in email body!")
    #
    #     otp_digits = otp_match.group()
    #     print("OTP digits found:", otp_digits)
    #
    #     # STEP 5: CONVERT TO ARRAY
    #     otp_array = list(otp_digits)
    #     print("OTP array:", otp_array)
    #
    #     # STEP 6: SWITCH BACK
    #     self.driver.switch_to.default_content()
    #     print("Switched back to main window.")
    #
    #     return otp_array

    # def get_otp(self, max_wait=60):
    #     print("Waiting for OTP email...")
    #
    #     start_time = time.time()
    #
    #     # STEP 1: WAIT FOR THE FIRST EMAIL & OPEN IT
    #     while time.time() - start_time < max_wait:
    #         try:
    #             print("Trying to locate first email...")
    #             first_email = self.wait.until(
    #                 EC.presence_of_element_located(
    #                     (By.XPATH, "//table[contains(@class,'table-striped')]//tr[1]")
    #                 )
    #             )
    #             print("Email FOUND → Clicking...")
    #             first_email.click()
    #             break
    #         except Exception as e:
    #             print("Email not arrived yet... refreshing | Error:", e)
    #             time.sleep(2)
    #             self.driver.refresh()
    #
    #     # STEP 2: SWITCH TO EMAIL BODY IFRAME
    #     print("Switching to iframe...")
    #     self.wait.until(
    #         EC.frame_to_be_available_and_switch_to_it((By.ID, "html_msg_body"))
    #     )
    #     print("Iframe switched!")
    #
    #     # STEP 3: READ OTP TEXT
    #     print("Looking for OTP text...")
    #     otp_element = self.wait.until(
    #         EC.presence_of_element_located(
    #             (By.XPATH, "//*[contains(text(),'OTP') or contains(text(),'otp')]")
    #         )
    #     )
    #     otp_text = otp_element.text
    #     print("OTP Raw Text Found:", otp_text)
    #
    #     # STEP 4: EXTRACT NUMBERS ONLY
    #     otp_digits = "".join(filter(str.isdigit, otp_text))
    #     print("OTP Digits Extracted:", otp_digits)
    #
    #     # STEP 5: CONVERT TO ARRAY
    #     otp_array = list(otp_digits)
    #     print("OTP Array:", otp_array)
    #
    #     # STEP 6: SWITCH BACK
    #     self.driver.switch_to.default_content()
    #     print("Back to main window")
    #
    #     return otp_array

    # Here is a original code
    def get_otp(self, max_wait=60):
        print("Waiting for OTP email...")

        start_time = time.time()

        # STEP 1: WAIT FOR THE FIRST EMAIL & OPEN IT
        while time.time() - start_time < max_wait:
            try:
                print("Trying to locate first email...")
                first_email = self.wait.until(
                    EC.presence_of_element_located(
                        (By.XPATH, "//table[contains(@class,'table-striped')]//tr[1]")
                    )
                )
                print("Email FOUND → Clicking...")
                first_email.click()
                break
            except Exception as e:
                print("Email not arrived yet... refreshing | Error:", e)
                time.sleep(2)
                self.driver.refresh()

        # STEP 2: SWITCH TO EMAIL BODY IFRAME
        print("Switching to iframe...")
        self.wait.until(
            EC.frame_to_be_available_and_switch_to_it((By.ID, "html_msg_body"))
        )
        print("Iframe switched!")

        # STEP 3: GET ALL VISIBLE TEXT FROM IFRAME
        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        print("Full Iframe Text:\n", body_text)

        # STEP 4: EXTRACT NUMBERS ONLY
        # otp_digits = "".join(filter(str.isdigit, body_text))
        #
        # if otp_digits:
        #     otp = otp_digits[:6]
        #     otp_array = list(otp)
        #     print("✔ OTP Found:", otp)
        #     print("✔ OTP Array:", otp_array)
        #     return otp_array
        #
        # print("❌ No digits found in the email!")
        # return None

        otp_digits = "".join(filter(str.isdigit, body_text))
        pyperclip.copy(otp_digits)
        print("OTP copied to clipboard:", otp_digits)
        # print("OTP Digits Extracted:", otp_digits)

        # STEP 5: CONVERT TO ARRAY
        otp_array = list(otp_digits)
        print("OTP Array:", otp_array)

        # STEP 6: SWITCH BACK
        self.driver.switch_to.default_content()
        print("Back to main window")

        return otp_array

    # def get_otp(self, max_wait=60):
    #     print("Waiting for OTP email...")
    #
    #     start_time = time.time()
    #
    #     while time.time() - start_time < max_wait:
    #         try:
    #             # CLICK FIRST EMAIL ROW (Mailinator updated UI)
    #             first_email = self.wait.until(
    #                 EC.visibility_of_element_located(
    #                     (By.XPATH, "//table[contains(@class,'table-striped')]//tr[1]")
    #                 )
    #             )
    #             first_email.click()
    #             print("Email row clicked!")
    #             break
    #         except:
    #             time.sleep(3)
    #             self.driver.refresh()
    #
    #     # Read OTP from email body
    #     self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "html_msg_body")))
    #
    #     otp_text = self.wait.until(
    #         EC.visibility_of_element_located(
    #             (By.XPATH, "//*[contains(text(),'OTP') or contains(text(),'otp')]")
    #         )
    #     ).text
    #
    #     time.sleep(10)
    #
    #
    #     otp = "".join(filter(str.isdigit, otp_text))
    #     print("OTP Found:", otp)
    #
    #     # self.driver.switch_to.default_content()
    #
    #     return otp

    def return_to_main_tab(self):
        """Switch back to the original tab where signup was happening."""
        self.driver.switch_to.window(self.main_tab)
        print("Returned to main signup page.")
