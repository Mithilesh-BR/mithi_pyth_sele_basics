# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# serv_obj = Service('C:\drivers\chromedriver-win64\chromedriver.exe')
# driver = webdriver.Chrome(service=serv_obj)
#
# driver.get('https://www.youtube.com/')
# driver.get('https://www.flipkart.com/')
# driver.maximize_window()
#
# for i in range(10):
#
#     driver.back()
#     time.sleep(5)
#
#     driver.forward()
#     time.sleep(5)
#
# driver.close()