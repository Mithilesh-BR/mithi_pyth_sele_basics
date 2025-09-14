
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# import time
# import Xutils
#
# # options=webdriver.ChromeOptions()
# # options.add_argument("--disable-notifications")
#
# # to keep browser opened after script ends
# chrome_options=Options()
# chrome_options.add_experimental_option("detach",True)
# chrome_options.add_argument("--disable-notifications")
#
# serv_obj=Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service=serv_obj, options=chrome_options)
# driver.implicitly_wait(10)
#
# driver.maximize_window()
# driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
#
#
# # my_alert=driver.switch_to.alert
# # my_alert.dismiss()
#
# file = 'D:\fixeddeposit.xlsx'
# rows= Xutils.getrowcount(file, 'sheet2')
#
#
# for r in range(2,rows+1):
#
#     principal= Xutils.readdata(file, "Sheet2", r, 1)
#     roi= Xutils.readdata(file, "Sheet2", r, 2)
#     per1= Xutils.readdata(file, "Sheet2", r, 3)
#     per2= Xutils.readdata(file, "Sheet2", r, 4)
#     freq= Xutils.readdata(file, "Sheet2", r, 5)
#     exp_value= Xutils.readdata(file, "sheet2", r, 6)
#
#     driver.find_element(By.XPATH,"//input[@id='principal']").send_keys(principal)
#     driver.find_element(By.XPATH,"//input[@id='interest']").send_keys(roi)
#     driver.find_element(By.XPATH,"//input[@id='tenure']").send_keys(per1)
#
#     perioddrop=Select(driver.find_element(By.XPATH,"//select[@id='tenurePeriod']"))
#     perioddrop.select_by_visible_text(per2)
#
#     frequencydrop=Select(driver.find_element(By.XPATH,"//select[@id='frequency']"))
#     frequencydrop.select_by_visible_text(freq)
#
#     driver.find_element(By.XPATH,"//div[@class='cal_div']//a[1]").click()
#     # driver.find_element(By.XPATH,"//*[@id="fdMatVal"]/div[2]/a[1]/img").click()
#
#     act_value=driver.find_element(By.XPATH,"//strong[normalize-space()]").text
#     # driver.find_element(By.XPATH,"//*[@id="resp_matval"]/strong").text
#
#
#     if float(exp_value)==float(act_value):
#         print('Test passed')
#         Xutils.writedata(file, 'sheet2', r, 8, Passed)
#         Xutils.fillgreencolor(file, 'sheet2', r, 8)
#
#     else:
#         print('Test Failed')
#         Xutils.writedata(file, 'sheet2', r, 8, Failed)
#         Xutils.fillredcolor(file, 'sheet2', r, 8)
#
#     driver.find_element(By.XPATH, "//img[@class='PL5']").click()
#     # driver.find_element(By.XPATH,"//*[@id="fdMatVal"]/div[2]/a[2]/img").click()
#     time.sleep(5)
#
# driver.close()