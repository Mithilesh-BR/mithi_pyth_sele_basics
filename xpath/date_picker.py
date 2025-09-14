
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.get("https://jqueryui.com/datepicker/")
# driver.maximize_window()
#
# driver.switch_to.frame(0)
#
# exp_date="30"
# exp_month="may"
# exp_year="1990"
#
# driver.find_element(By.XPATH,"//input[@class='hasDatepicker']").click()
#
# while True:
#     month=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
#     year=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text
#
#     if (month==exp_month and year==exp_year):
#         break;
#     else:
#         driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()
#         # driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-e']")
#
# all_dates=driver.find_element(By.XPATH,"//*[@class='ui-datepicker-calendar']")
#
# for date in all_dates:
#     if date.text==exp_date:
#         date.click()
#         break

# -----------------------------------------------------

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
# import time
#
# serv_obj = Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
#
# driver.get('https://www.dummyticket.com/dummy-ticket-for-visa-application/')
# driver.maximize_window()
# time.sleep(10)

# driver.find_element(By.XPATH,"//input[@id='dob']").click()
# time.sleep(10)
#
# month = Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-month']"))
# month.select_by_visible_text("May")
#
# year = Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year']"))
# year.select_by_visible_text("1990")
#
# all_dates = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tbody/tr/td/a")
#
# for date in all_dates:
#     if date.text == '30':
#         date.click()
#         break
#
# time.sleep(10)
# driver.close()
