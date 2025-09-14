
# from selenium.webdriver.support.select import Select
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time


# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# time.sleep(40)
# driver.get("https://www.opencart.com/index.php?route=account/register")
# driver.maximize_window()
# time.sleep(40)

# dropcountry = Select(driver.find_element(By.XPATH,"//select[@id='input-country']"))
# # dropcountry.select_by_visible_text("kenya")
# dropcountry.select_by_index(10)
# dropcountry.select_by_value("8")

# alloptions=dropcountry.options
#
# for opt in alloptions:
#     print(opt.text)

# for opt in alloptions:
#     if opt.text=="india":
#         opt.click()
#         break

# alloptions=driver.find_elements(By.XPATH,"//*[@id='input-country']/option")
# print(len(alloptions))