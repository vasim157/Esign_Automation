import time

# REUSABLE EMAIL AND PASSWORD FUNCTION
# ------------------------------------------------------------
from com.Esign.Script.Login_Script import login_with_last_user
from com.Esign.Pom.profile_pom import profile
from com.Esign.Pom.Create_Account_Pom import CreateAccountPage
from com.Esign.utils.Random_Email_Password import generate_random_user, generate_random_password
from com.Esign.Script.Create_account import test_create_account
from com.Esign.utils.Random_Email_Password import update_password_in_excel


def profile_login():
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

    profile_page.click_edit_profile()
    time.sleep(10)

    # Upload Image
    profile_page1 = CreateAccountPage(driver)
    file_path = r"C:\Users\Amp Guest\Documents\sample.png"
    profile_page1.upload_file(file_path)
    print("Profile image uploaded.")
    time.sleep(5)
    profile_page.click_set_save_profile()


    user_data = generate_random_user()
    user_list = list(user_data)

    first_name1 = user_list[0]
    last_name1 = user_list[1]

    profile_page.enter_business_Firstname1(first_name1)
    # time.sleep(5)
    profile_page.enter_business_Lastname2(last_name1)
    time.sleep(5)
    profile_page.click_save_profile()
    profile_page.take_screenshot("profile.png")
    # time.sleep(5)

    print("Profile has been successfully Updated.")
if __name__ == "__main__":
    profile_login()
