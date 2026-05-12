from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# OPEN CHROME
driver = webdriver.Chrome(
    service=Service(
        ChromeDriverManager().install()
    )
)

# OPEN WEBSITE
driver.get("http://127.0.0.1:5000")

# MAXIMIZE WINDOW
driver.maximize_window()

# WAIT
time.sleep(2)

# CHECK TITLE
assert "TaskFlow" in driver.title

print("Homepage Test Passed ✅")

# CLOSE BROWSER
driver.quit()