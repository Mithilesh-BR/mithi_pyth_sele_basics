# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# serv_obj= Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.get("https://www.selenium.dev/selenium/docs/api/java/index.html?overview-summary.html")
# driver.maximize_window()
#
# # driver.switch_to.frame("iframeResult")
# # driver.switch_to.frame("/html/body/iframe")
# time.sleep(2)
# driver.find_element(By.LINK_TEXT,"org.openqa.selenium").click()
# time.sleep(2)
# driver.find_element(By.title,"class in org.openqa.selenium").Click()
# # driver.switch_to.default_content()
#
# time.sleep(2)
# driver.close()