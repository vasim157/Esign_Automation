# REUSABLE EMAIL AND PASSWORD FUNCTION
# ------------------------------------------------------------
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import wait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from com.Esign.Script.Login_Script import login_with_last_user
from com.Esign.Pom.Edit_signature_POM import signature_edit
from com.Esign.utils.Random_Email_Password import generate_random_user, generate_random_email, generate_random_phone


def copy_signature():
    # 🔥 Login with last saved user
    driver, email, password = login_with_last_user()
    pas_word = password

    print("Logged in as:", email)
    driver.implicitly_wait(20)
    # wait = WebDriverWait(driver, 30)
    # ------------------------------------------------------------
    #SCROLLER TO BOTTOM -------------------------------------------------

    container = driver.find_element(By.CSS_SELECTOR, ".overflow-auto")
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", container)



    edit1_signature = signature_edit(driver)
    edit1_signature.click_icon_signature()


    edit1_signature.edit_sign()


    layout = signature_edit(driver)
    selected_layout = layout.select_layout()
    print("Clicked:", selected_layout)



    layout.click_info()


    container = driver.find_element(By.ID, "signature_editor_sidebar_content")

    driver.execute_script("arguments[0].scrollTop = 0;", container)
    time.sleep(5)

    user_data = generate_random_user()
    user_list = list(user_data)
    user_data1 = generate_random_email()
    user_list1 = list(user_data1)
    phone1 = generate_random_phone()


    Fullname1 = user_list[0]
    subtitle1 = user_list[1]
    company1 = user_list[2]
    email1 = user_list1

    edit1_signature.enter_fullname(Fullname1)
    edit1_signature.apply_random_style()
    time.sleep(5)

    edit1_signature.enter_subtitle(subtitle1)
    edit1_signature.apply_random_style()
    time.sleep(5)

    edit1_signature.enter_company_name(company1)
    edit1_signature.apply_random_style()
    time.sleep(5)

    edit1_signature.enter_email1(email1)
    edit1_signature.apply_random_style()
    time.sleep(5)

    edit1_signature.enter_phone1(phone1)
    edit1_signature.apply_random_style()
    time.sleep(5)


    edit1_signature.apply_random_style()
    time.sleep(5)

if __name__ == "__main__":
    copy_signature()

