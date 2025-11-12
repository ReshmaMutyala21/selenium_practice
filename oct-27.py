
from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(options=opts)
"""driver.get("https://www.amazon.in/")
driver.maximize_window()
sleep(3)
driver.refresh()
sleep(3)
#find_element("xpath","//button[text()='Continue shopping']").click()
#driver.find_element("xpath","//button[@class='a-button-text']").click()
driver.find_element("xpath","//a[@class='nav-a  'and @data-csa-c-slot-id='nav_cs_8']").click()"""

"""driver.get("https://www.nykaa.com/")
driver.maximize_window()
sleep(3)
#driver.find_element("xpath","//span[@class='css-7yndtp']").click()
#sleep(2)
#driver.find_element("xpath","//button[@class='css-1na4kzg' and @kind='secondary']")
#sleep(2)
#driver.find_element("xpath","//div[@label='Mobile Number' and @class='css-xyg0vs']").send_keys("9030921793")
driver.find_element("xpath","//button[text()='Sign in']").click()
#driver.find_element("xpath","//button[text()='Sign in with Mobile / Email']").click()
driver.find_element("xpath","//input[@label='Mobile Number' and @class='css-1vr4lgq']").send_keys("9030921793")
driver.find_element("xpath","//button[text()='Send OTP']").click()"""

driver.get("https://www.hotstar.com/in/home")
sleep(2)
driver.find_element("xpath","//p[text()='Search']").send_keys("BigBoss")
