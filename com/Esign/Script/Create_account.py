import time
import pyperclip
from pip._internal.cli.cmdoptions import json
from selenium import webdriver
from selenium.webdriver import Keys
from com.Esign.utils.read_credential import add_user

from com.Esign.Pom.Create_Account_Pom import CreateAccountPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from com.Esign.utils.read_credential import add_user, read_credentials
from com.Esign.utils.Random_Email_Password import generate_random_user, select_random_dropdown_option, \
    select_random_checkbox_option, select_random_radio_option, generate_random_email, generate_random_password
from com.Esign.utils.mailinator import MailinatorPage


# EXCEL_FILE = "../Data/user_credentials.xlsx"
#
#
# def test_create_account():
#     # Launch Browser
#     driver = webdriver.Chrome()
#     driver.implicitly_wait(20)
#     wait = WebDriverWait(driver, 30)
#     driver.maximize_window()
#
#     account_page = CreateAccountPage(driver)
#     url = "https://betaapp.customesignature.com/signup/verifyemail"
#     # sign = "https://betaapp.customesignature.com/signin"
#     # Optional: Read existing users from Excel
#     all_users = read_credentials()
#     print("Existing users:")
#     for idx, (email, password) in enumerate(all_users, start=1):
#         print(f"{idx}. Email: {email}, Password: {password}")
#
#     # ----------------------------
#     # Signup flow with retry
#     # ----------------------------
#     signup_email = generate_random_email()
#     signup_password = generate_random_password()
#
#     while True:
#         account_page.open_url(url)
#         account_page.enter_business_email(signup_email)
#         account_page.enter_password(signup_password)
#         account_page.click_SignIN()
#
#         print("Signup submitted using:", signup_email)
#
#         time.sleep(3)
#         current_url = driver.current_url
#
#         # Check if user already exists
#         if "signin" in current_url.lower():
#             print("⚠ User already registered → generating new credentials")
#             signup_email = generate_random_email()
#             signup_password = generate_random_password()
#             continue
#         else:
#             print("✅ New User → Email accepted")
#             break


EXCEL_FILE = "../Data/user_credentials.xlsx"


def test_create_account():
    driver = webdriver.Chrome()
    driver.implicitly_wait(20)
    wait = WebDriverWait(driver, 30)
    driver.maximize_window()

    account_page = CreateAccountPage(driver)

    # ---- RANDOM CREDS ----
    signup_email = generate_random_email()
    signup_password = generate_random_password()

    print("\n==============================")
    print("  STARTING SIGN-IN ATTEMPT")
    print("==============================\n")

    # 1️⃣ GO TO SIGN-IN PAGE
    signin_url = "https://staging.customesignature.com/signin"
    account_page.open_url(signin_url)

    # ENTER RANDOM EMAIL + PASSWORD
    account_page.enter_signin_email(signup_email)
    account_page.enter_signin_password(signup_password)
    account_page.click_SignIN()

    time.sleep(3)

    # DETECT ERROR
    current_url = driver.current_url
    if "signup" in current_url.lower() or "verifyemail" in current_url.lower():
        print("⚠ Auto-redirected → Email invalid → Proceeding to Signup flow")
    else:
        try:
            # Look for error popup / alert
            error = driver.find_element(By.XPATH, "//*[contains(text(),'not valid') or contains(text(),'Invalid')]")
            print("⚠ Sign-in blocked → Invalid email → Proceeding to Signup")
        except:
            print("⚠ Sign-in did not show error, but redirect failed. Proceeding to Signup anyway.")

    # ------------------------------------
    # 2️⃣ SIGN-UP PAGE
    # ------------------------------------
    print("\n==============================")
    print("        SIGN-UP FLOW")
    print("==============================\n")

    signup_url = "https://staging.customesignature.com/signup"
    account_page.open_url(signup_url)

    # ENTER NEW EMAIL + PASSWORD
    account_page.enter_business_email(signup_email)
    account_page.enter_password(signup_password)
    account_page.click_continue()

    print("Signup email submitted:", signup_email)





    # ----------------------------
    # OTP Handling
    # ----------------------------
    current_tab = driver.current_window_handle
    mailinator = MailinatorPage(driver, wait)
    mailinator.open_mailinator(signup_email)
    time.sleep(5)
    otp_array = mailinator.get_otp()
    time.sleep(5)

    driver.switch_to.window(current_tab)
    time.sleep(5)

    for i, digit in enumerate(otp_array, start=1):
        driver.find_element(By.ID, f"otp_{i}").send_keys(digit)

    account_page.click_continue1()
    print("✅ Signup completed successfully with:", signup_email)

    # ---------------------------------------------------
    # ✅ SAVE USER INTO EXCEL (THIS WAS MISSING)
    # ---------------------------------------------------
    add_user(signup_email, signup_password)
    print("Saved into Excel:", signup_email, signup_password)

    # # # Step 4: Fill user details and submit
    first_name, last_names, phone, company = generate_random_user()

    account_page.enter_business_Firstname(first_name)
    account_page.enter_business_Lastname(last_names)
    account_page.enter_phone_number(phone)
    account_page.enter_company(company)
    time.sleep(15)
    industry_value = account_page.select_industry()
    print("Industry Selected:", industry_value)

    company_value =account_page.select_company_size()
    print("Company Selected:", company_value)

    job_value = account_page.select_job_title()
    print("Job Title Selected:", job_value)

    account_page.click_continue1()

    signature_no = account_page.select_member()
    print("How many Team Number", signature_no)

    email_platform =account_page.select_email()
    print("What Email Platform", email_platform)

    social_text = account_page.select_hear_about_us()
    print("Selected (Group 1):", social_text)

    bought_today = account_page.select_what_brought_you()
    print("Selected (Group 2):", bought_today)

    # esign_today = account_page.select_why_custom_esign()
    # print("Selected (Group 2):", esign_today)

    account_page.signup()
    # account_page.login()
    account_page.start()

    file_path = r"C:\Users\Amp Guest\Documents\sample.png"
    upload_image = account_page.upload_file(file_path)
    print("Uploaded Image:", upload_image)
    time.sleep(5)
    # account_page.scroll_to_bottom()
    file_path1 = r"C:\Users\Amp Guest\Documents\png-transparent-sample-stamp.png"
    upload_image1 = account_page.upload_file1(file_path1)
    print("Uploaded Image:", upload_image1)
    time.sleep(5)
    # Find the scrollable container
    container = driver.find_element(By.CSS_SELECTOR, "div.flex.gap-3.w-full.md\\:w-6\\/12.xl\\:w-7\\/12.flex-col")
    element = driver.find_element(By.PARTIAL_LINK_TEXT, "Terms and Conditions")

    # Step 1: Scroll full bottom
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", container)

    # Step 2: Ensure element is aligned at the bottom
    driver.execute_script("""
    arguments[0].scrollTop = arguments[1].offsetTop;
    """, container, element)

    account_page.set()
    account_page.next()
    account_page.save1()
    account_page.logout_user()
    time.sleep(15)



if __name__ == "__main__":
    test_create_account()
