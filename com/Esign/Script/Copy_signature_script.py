# REUSABLE EMAIL AND PASSWORD FUNCTION
# ------------------------------------------------------------
import time

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import wait
from selenium.webdriver.support import expected_conditions as EC

from com.Esign.Script.Login_Script import login_with_last_user
from com.Esign.Pom.profile_pom import profile

from com.Esign.utils.Random_Email_Password import generate_random_password, update_password_in_excel
from com.Esign.Pom.Copy_signature_POM import signature
from com.Esign.Generic.BaseClass import BaseClass

def copy_signature():
    # 🔥 Login with last saved user
    driver, email, password = login_with_last_user()
    pas_word = password

    print("Logged in as:", email)

    # ------------------------------------------------------------
    #SCROLLER TO BOTTOM --------------------------------------------------
    # scroll = BaseClass(driver)

    container = driver.find_element(By.CSS_SELECTOR, ".overflow-auto")
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", container)

    time.sleep(5)

    click_signature = signature(driver)
    click_signature.copy_signature()
    time.sleep(5)
    container = driver.find_element(By.CSS_SELECTOR, ".overflow-auto")
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", container)

    time.sleep(5)
    click_signature.copy()
    time.sleep(5)

    # Step 2: Open a NEW TAB
    driver.execute_script("window.open('');")

    # Step 3: Switch to the new tab
    driver.switch_to.window(driver.window_handles[-1])

    # Step 4: Load the online text editor
    driver.get("https://www.editpad.org/")
    time.sleep(2)

    # Step 5: Paste into the editor
    editor = driver.find_element(By.ID, "textarea__editor")
    editor.click()

    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
    time.sleep(10)

if __name__ == "__main__":
    copy_signature()