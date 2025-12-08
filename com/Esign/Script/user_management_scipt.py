# REUSABLE EMAIL AND PASSWORD FUNCTION
# ------------------------------------------------------------
import time

from com.Esign.Script.Login_Script import login_with_last_user
from com.Esign.Pom.profile_pom import profile

from com.Esign.utils.Random_Email_Password import generate_random_password, update_password_in_excel, \
    generate_random_user, generate_random_email
from com.Esign.Pom.management_POM import addsubuser


def Add_subuser():
    # 🔥 Login with last saved user
    driver, email, password = login_with_last_user()
    # pas_word = password

    print("Logged in as:", email)

    # ------------------------------------------------------------
    profile_page = profile(driver)
    profile_page.click_profile()
    time.sleep(5)
    profile_page.click_account()
    time.sleep(5)

    add_user = addsubuser(driver)
    add_user.click_user()
    time.sleep(5)
    add_user.click_to_add_user()
    time.sleep(5)

    user_data = generate_random_user()
    user_list = list(user_data)

    first_name1 = user_list[0]
    last_name1 = user_list[1]

    profile_page.enter_business_Firstname1(first_name1)
    time.sleep(5)
    profile_page.enter_business_Lastname2(last_name1)
    time.sleep(5)

    new_email = generate_random_email()
    add_user.new_user_email(new_email)
    time.sleep(5)

    permissions = addsubuser(driver)
    selected_perm = permissions.select_random_permission()
    print("Clicked:", selected_perm)

    add_user.click_invite()
    time.sleep(5)
    add_user.take_screenshot("added_subuser.png")

if __name__ == "__main__":
    Add_subuser()

