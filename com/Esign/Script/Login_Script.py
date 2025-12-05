# import time
# from selenium import webdriver
# from selenium.webdriver.support.wait import WebDriverWait
#
# from com.Esign.Pom.Create_Account_Pom import CreateAccountPage
# from com.Esign.Pom.Login_Pom import LoginPage
# from com.Esign.utils.read_credential import get_last_credentials
#
# EXCEL_FILE = "../Data/user_credentials.xlsx"
#
# def test_login():
#     driver = webdriver.Chrome()
#     driver.implicitly_wait(20)
#     wait = WebDriverWait(driver, 30)
#     driver.maximize_window()
#
#     account_page = CreateAccountPage(driver)
#
#     # 👉 READ LAST REGISTERED CREDS FROM EXCEL
#     signup_email, signup_password = get_last_credentials(EXCEL_FILE)
#
#     print("\n==============================")
#     print("     LOGIN USING LAST USER")
#     print("==============================\n")
#
#     print("Email  :", signup_email)
#     print("Pass   :", signup_password)
#
#     # 1️⃣ GO TO SIGN-IN PAGE
#     signin_url = "https://betaapp.customesignature.com/signin"
#     account_page.open_url(signin_url)
#
#     # 2️⃣ ENTER EMAIL & PASSWORD
#     account_page.enter_signin_email(signup_email)
#     account_page.enter_signin_password(signup_password)
#     account_page.click_SignIN()
#
#     # Wait & finish
#     time.sleep(5)
#     driver.quit()

# login_utils.py

import time
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from com.Esign.Pom.Create_Account_Pom import CreateAccountPage
from com.Esign.utils.read_credential import get_last_credentials
from com.Esign.utils.read_credential import EXCEL_FILE


def login_with_last_user():
    """
    Full login method in ONE function.
    Returns driver + email + password
    so other scripts can continue running.
    """

    # Launch browser
    driver = webdriver.Chrome()
    driver.implicitly_wait(20)
    wait = WebDriverWait(driver, 30)
    driver.maximize_window()

    account_page = CreateAccountPage(driver)

    # Load last email/password
    signup_email, signup_password = get_last_credentials(EXCEL_FILE)

    print("\n============================")
    print("   LOGIN USING LAST USER")
    print("============================")
    print("Email :", signup_email)
    print("Pass  :", signup_password)

    # Open signin page
    signin_url = "https://staging.customesignature.com/signin"
    account_page.open_url(signin_url)

    # Enter credentials
    account_page.enter_signin_email(signup_email)
    account_page.enter_signin_password(signup_password)
    account_page.click_SignIN()

    time.sleep(5)

    # Return driver + creds (useful for next scripts)
    return driver, signup_email, signup_password

