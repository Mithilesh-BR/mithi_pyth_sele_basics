# from selenium import webdriver
# import time
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
#
# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj)
#
# driver.maximize_window()
# driver.get("https://en.wikipedia.org/wiki/Jnanpith_Award")
# #
# total_rows=len(driver.find_elements(By.XPATH,"//table[@class='wikitable plainrowheaders sortable jquery-tablesorter']//tbody/tr"))
# print("Total number of Rows:", total_rows)
#
# total_columns=len(driver.find_elements(By.XPATH,"//table[@class='wikitable plainrowheaders sortable jquery-tablesorter']//tr[1]/td"))
# print("Total number of columns:", total_columns)
#
# data=driver.find_element(By.XPATH,"//table[@class='wikitable plainrowheaders sortable jquery-tablesorter']//tr[3]/td[2]")
# print(data.text)
#
# for r in range(2,total_rows+1):
#     for c in range(1,total_columns+1):
#         data = driver.find_element(By.XPATH,"//table[@class='wikitable plainrowheaders sortable jquery-tablesorter']//tr["+str(r)+"]/td["+str(c)+"]")
#         print(data.text,end="               ")
#     print()

# for r in range(1,total_rows+1):
#     data = driver.find_element(By.XPATH,
#                                "//table[@class='wikitable plainrowheaders sortable jquery-tablesorter']//tr/td[2]")
#     print(data.text)

# ---------------------------------------------------------------------------------------------

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
#
# # serv_obj=Service(C:\drivers\chromedriver-win64\chromedriver.exe)
# driver=webdriver.Chrome(service=Service("C:\drivers\chromedriver-win64\chromedriver.exe"))
#
# driver.maximize_window()
# driver.get("https://testautomationpractice.blogspot.com/")
#
# total_rows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
# print(total_rows)
#
# total_columns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr[1]/th"))
# print(total_columns)
#
# for r in range(2,total_rows+1):
#     for c in range(1,total_columns+1):
#         data=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
#         print(data,end="             ")
#     print()

# for r in range(2,total_rows+1):
#
#     column_one=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td[1]").text
#     print(column_one)


# for r in range(2,total_rows+1):
#
#     Author_name=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td[2]").text
#
#     if Author_name=="Amit":
#
#         price = driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td[4]").text
#         subject = driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td[3]").text
#         book_name = driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(r)+"]/td[1]").text
#         print(Author_name,"       ",price,"           ",subject,"         ",book_name)
#
# driver.close()