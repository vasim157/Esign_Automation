import os

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BaseClass:
    """Base class for all Page Objects — reusable Selenium methods."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 50)



    # ===============================
    # Element Finders
    # ===============================
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def finds(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    # ===============================
    # Element Actions
    # ===============================
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    # ===============================
    # Page/Utility Actions
    # ===============================
    def open_url(self, url):
        self.driver.get(url)

    # def scroll_to_element(self, locator):
    #     element = self.find(locator)
    #     self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        # self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", element)
    def scroll_to_element(self, by, locator):
        element = self.driver.find_element(by, locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def take_screenshot(self, filename="screenshot.png"):
        # self.driver.save_screenshot(filename)
        # Save screenshot in the same path where script runs
        # Folder where screenshot should be saved
        folder_path = r"C:\Users\Amp Guest\PycharmProjects\Esign_Project\com\Esign\Data\Image"

        # Create folder if not exists
        os.makedirs(folder_path, exist_ok=True)

        # Full file path (folder + filename)
        file_path = os.path.join(folder_path, filename)

        # Save screenshot
        self.driver.save_screenshot(file_path)

        print(f"Screenshot saved at: {file_path}")
        return file_path