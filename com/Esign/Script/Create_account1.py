
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from com.Esign.utils.read_credential import add_user, read_credentials
from com.Esign.utils.Random_Email_Password import generate_random_user, select_random_dropdown_option, select_random_checkbox_option, select_random_radio_option

EXCEL_FILE = "../Data/user_credentials.xlsx"


# -----------------------------------------------------
# Read email + password from Excel
# -----------------------------------------------------
# def read_credential(filename=EXCEL_FILE):
#
#     if not os.path.exists(filename):
#         print("Excel not found → creating new...")
#         create_excel_file(filename)
#
#     try:
#         workbook = load_workbook(filename)
#         sheet = workbook["Credentials"]
#         return sheet["A2"].value, sheet["B2"].value
#
#     except:
#         print("Excel corrupted → creating new...")
#         create_excel_file(filename)
#         workbook = load_workbook(filename)
#         sheet = workbook["Credentials"]
#         return sheet["A2"].value, sheet["B2"].value

if __name__ == "__main__":
    # Read existing users
    all_users = read_credentials()
    print("Existing users:")
    for idx, (email, password) in enumerate(all_users, start=1):
        print(f"{idx}. Email: {email}, Password: {password}")

    # Add a new user (simulate registration)
    print("\nRegistering a new user...")
    new_email, new_password = add_user()


# -----------------------------------------------------
# START AUTOMATION
# -----------------------------------------------------
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)   # waits up to 30 seconds


# -----------------------------------------------------
# STEP 1: OPEN SIGNUP PAGE
# -----------------------------------------------------
driver.get("https://betaapp.customesignature.com/signup/verifyemail")
current_tab = driver.current_window_handle
driver.maximize_window()

# email, password = read_credential()

# Fill signup form
wait.until(EC.visibility_of_element_located((By.ID, "ve_email"))).send_keys(email)
driver.find_element(By.ID, "ve_password").send_keys(password)
driver.find_element(By.ID, "verify_email_submit_button").click()

print("Signup submitted using:", email)


# -----------------------------------------------------
# STEP 2: OPEN MAILINATOR
# -----------------------------------------------------
driver.switch_to.new_window('tab')   # or use: driver.execute_script("window.open('');")
time.sleep(10)
driver.get("https://www.mailinator.com/")

wait.until(EC.visibility_of_element_located((By.ID, "search"))).send_keys(email)
time.sleep(10)
driver.find_element(By.XPATH, "//button[@onclick=\"changeInbox('search'); return false;\"]").click()





# -----------------------------------------------------
# STEP 3: WAIT UNTIL OTP EMAIL ARRIVES
# -----------------------------------------------------
print("Waiting for OTP email...")

otp_mail = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//tr[contains(@class,'ng-scope')]")
    )
)

otp_mail.click()
print("OTP email opened!")


# -----------------------------------------------------
# STEP 4: WAIT FOR OTP INSIDE EMAIL
# -----------------------------------------------------
driver.switch_to.frame("html_msg_body")    # mail content frame

otp_text = WebDriverWait(driver, 20).until(
    EC.visibility_of_element_located(
        (By.XPATH, "//*[contains(text(),'OTP') or contains(text(),'otp')]")
    )
).text
time.sleep(10)
print("OTP Content Found:", otp_text)
#
# # Extract digits only
otp = "".join(filter(str.isdigit, otp_text))

driver.switch_to.default_content()


# -----------------------------------------------------
# STEP 5: RETURN TO SITE & WAIT UNTIL OTP FIELDS ARE READY
# -----------------------------------------------------
driver.switch_to.window(current_tab)
time.sleep(10)


continue1 =  driver.find_element(By.ID,"verifyOTP")
timeout = 30  # maximum wait time in seconds
poll_frequency = 0.5  # check every 0.5 seconds

while True:
    if continue1.is_enabled():
        continue1.click()
        print("Button clicked!")
        break
    else:
        print("Waiting for button to be enabled...")
        time.sleep(poll_frequency)

time.sleep(10)
print("OTP IS VALID")

first_name, last_name, phone, company = generate_random_user()

driver.find_element(By.ID, "user_first_name").send_keys(first_name)
time.sleep(10)
driver.find_element(By.ID, "user_last_name").send_keys(last_name)
time.sleep(10)
driver.find_element(By.ID, "user_phone").send_keys(phone)
time.sleep(10)
driver.find_element(By.ID, "user_organization").send_keys(company)
time.sleep(10)

dropdowns = driver.find_elements(By.CSS_SELECTOR, "div.kt-select-display.kt-select")

# First dropdown
selected1 = select_random_dropdown_option(
    driver,
    dropdowns[0],
    "li.kt-select-option"
)
print("First Selected:", selected1)
time.sleep(3)
# Second dropdown
selected2 = select_random_dropdown_option(
    driver,
    dropdowns[1],
    "li.kt-select-option"
)
print("Second Selected:", selected2)
time.sleep(3)
# Third dropdown
selected3 = select_random_dropdown_option(
    driver,
    dropdowns[2],
    "li.kt-select-option"
)
print("Third Selected:", selected3)
time.sleep(3)

submit = driver.find_element(By.ID, "next1").click()
time.sleep(10)

# Fourth dropdown
selected4 = select_random_dropdown_option(
    driver,
    dropdowns[3],
    "li.kt-select-option"
)
print("Fourth Selected:", selected4)
time.sleep(3)

# Fifth dropdown
selected5 = select_random_dropdown_option(
    driver,
    dropdowns[4],
    "li.kt-select-option"
)
print("Fifth Selected:", selected5)
time.sleep(3)

#click on Check box
selected1 = select_random_radio_option(driver, "how_did_you_hear_about_us")
print("Selected (Group 1):", selected1)
time.sleep(3)

selected2 = select_random_checkbox_option(driver, "what_brought_you")
print("Selected (Group 2):", selected2)
time.sleep(3)

submit = driver.find_element(By.ID, "userRegisterFormSubmit").click()
time.sleep(3)

driver.find_element(By.PARTIAL_LINK_TEXT, "Login").click()
time.sleep(3)

driver.find_element(By.PARTIAL_LINK_TEXT, "Get Started").click()
time.sleep(3)
