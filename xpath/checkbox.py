# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# serv_obj=Service('C:\drivers\chromedriver-win64\chromedriver.exe')
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()

# driver.find_element(By.XPATH,"//input[@id='wednesday']").click()
# time.sleep(5)


# checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
#
# print(len(checkboxes))

# for i in range(len(checkboxes)-2,len(checkboxes)):
#     checkboxes[i].click()

# for i in range(0,len(checkboxes)-5):
#     checkboxes[i].click()


# for i in range(len(checkboxes)):
#     checkboxes[i].click()
# time.sleep(10)
# for i in range(len(checkboxes)):
#     checkboxes[i].click()

# for checkbox in checkboxes:
#     checkbox.click()

# for checkbox in checkboxes:
#     weekname=checkbox.get_attribute('id')
#     if weekname == 'tuesday' or weekname=='friday':
#         checkbox.click()

# time.sleep(5)
#
# driver.close()