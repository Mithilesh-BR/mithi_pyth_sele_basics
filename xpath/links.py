# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()
#
# driver.find_element(By.LINK_TEXT,"Digital downloads ").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Digital").click()

# links= driver.find_elements(By.XPATH, "//a")
# or
# links=driver.find_elements(By.TAG_NAME,"a")
# print(len(links))
#
# for link in links:
#     print(link.text)
# time.sleep(5)
# driver.close()



# -------------------------------------------------broken_links-requestmodule---------------------------------------


# import requests as requests
#
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
#
# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.get("http://www.deadlinkcity.com/")
# driver.maximize_window()
#
# all_links=driver.find_elements(By.TAG_NAME,"a")
# print(len(all_links))
#
# count=0
# for link in all_links:
#     url=link.get_attribute('href')
#     try:
#         res = requests.head(url)
#     except:
#         None
#
#     if res.status_code>=400:
#         print(url,"is broken link")
#         count+=1
#     else:
#         print(url,"is valid link")
#
# print("Totalnumber of broken links:",count)