from os import login_tty

from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(options=opts)
driver.get("https://www.lenskart.com/")
driver.maximize_window()
sleep(2)
driver.refresh()
sleep(3)
if driver.title == "Lenskart.com® - Buy Eyeglasses, Sunglasses & Contact Lens":
    sign_up = driver.find_element("xpath","//span[text()='Sign Up']")
    if sign_up.is_displayed():
        sign_up.click()
        first_name = driver.find_element("xpath","(//input[@class='sc-875ab3ac-0 cNQMhP'])[1]")
        if first_name.is_displayed():
            first_name.send_keys("Reshma")
            last_name = driver.find_element("xpath", "(//input[@class='sc-875ab3ac-0 cNQMhP'])[2]")
            if last_name.is_displayed():
                last_name.send_keys("Muthyala")
                mobile_num = driver.find_element("xpath", "(//input[@class='sc-875ab3ac-0 cNQMhP'])[3]")
                if mobile_num.is_displayed():
                    mobile_num.send_keys("9014557758")
                    email = driver.find_element("xpath", "(//input[@class='sc-875ab3ac-0 cNQMhP'])[4]")
                    if email.is_displayed():
                        email.send_keys("reshmaamutyalaa@gmail.com")
                        password = driver.find_element("xpath", "(//input[@class='sc-875ab3ac-0 cNQMhP'])[5]")
                        if password.is_displayed():
                            password.send_keys("sweetie2003")
                            check = driver.find_element("xpath","//div[@id='whatsapp-updates']")
                            check.click()
                            sleep(6)
                            check.click()
                            if check.is_selected():
                                print("check box is selected")
                            else:
                                print("check box is not selected")
                                button = driver.find_element("xpath","//button[text()='Create an Account']")
                                if button.is_enabled():
                                    button.click()
                                else:
                                    print("button is not enabled")
                        else:
                            print("password is not displayed")
                    else:
                        print("email is not displayed")
                else:
                    print("mobile number is not displayed")
            else:
                print("last name is not displayed")
        else:
            print("first name is not displayed")
    else:
        print("sign up is not displayed")
else:
    print("title is not displayed")
    



