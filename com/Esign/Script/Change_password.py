# REUSABLE EMAIL AND PASSWORD FUNCTION
# ------------------------------------------------------------
import time

from com.Esign.Script.Login_Script import login_with_last_user
from com.Esign.Pom.profile_pom import profile

from com.Esign.utils.Random_Email_Password import generate_random_password, update_password_in_excel
from com.Esign.Pom.change_password_POM import Change

def change_password():
    # 🔥 Login with last saved user
    driver, email, password = login_with_last_user()
    pas_word = password

    print("Logged in as:", email)

    # ------------------------------------------------------------
    profile_page = profile(driver)
    profile_page.click_profile()
    time.sleep(10)
    profile_page.click_account()
    time.sleep(10)


    c_password = Change(driver)
    c_password.click_change_password()
    time.sleep(10)

    c_password.enter_current_password(pas_word)
    signup_password = generate_random_password()
    c_password.enter_new_password(signup_password)
    c_password.enter_confirm_password(signup_password)
    time.sleep(5)
    c_password.Updatepassword()
    time.sleep(5)
    c_password.take_screenshot("change_password.png")

    # ★★★ SAVE NEW PASSWORD INTO EXCEL ★★★
    update_password_in_excel(email, signup_password)
    print("Password updated.", email, signup_password)


if __name__ == "__main__":
    change_password()


