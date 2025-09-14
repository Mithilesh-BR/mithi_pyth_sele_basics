# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import os
#
# serv_obj = Service('C:\drivers\chromedriver-win64\chromedriver.exe')
# driver = webdriver.Chrome(service=serv_obj)
#
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
#
# # driver.save_screenshot("C:\\Users\\91866\\PycharmProjects\\pythonProject1\\pythonProject\\pythonProject\\Selenium\\xpath\\flip.png")
# # driver.save_screenshot(os.getcwd()+ '\\flip.png')
# driver.get_screenshot_as_file(os.getcwd()+"\\flipper.png")
#
# driver.get_screenshot_as_png()
#
# driver.close()