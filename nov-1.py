from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(options=opts)
driver.get("https://www.youtube.com/")
driver.maximize_window()
sleep(2)
driver.refresh()
sleep(3)
driver.find_element("xpath","//input[@placeholder='Search']").send_keys("telugu songs")
driver.find_element("xpath","//button[@class='ytSearchboxComponentSearchButton']").click()
"""sleep(3)
driver.find_element("id","//input[@class='Pke_EE']").send_keys("iphone")
sleep(3)
driver.find_element("xpath","//button[@class='_2iLD__']").click()
sleep(3)"""


