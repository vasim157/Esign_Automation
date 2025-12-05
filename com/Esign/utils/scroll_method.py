from selenium.webdriver.common.by import By

from com.Esign.Script.Create_account1 import driver




container = driver.find_element(By.CSS_SELECTOR, ".overflow-auto")
driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", container)