
# from selenium.webdriver import ActionChains,Keys
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time

# serv_obj = Service("C:\drivers\chromedriver-win64\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
#
# driver.get("https://text-compare.com/")
# driver.maximize_window()
#
# inp1 = driver.find_element(By.XPATH, "//textarea[@id='inputText1']")
# inp2 = driver.find_element(By.XPATH, "//textarea[@id='inputText2']")
#
# inp1.send_keys("A to files referenced by HTML elements other")
# time.sleep(10)
#
# act = ActionChains(driver)
#
# act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
# act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
# act.send_keys(Keys.TAB).perform()
# act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
#
# time.sleep(10)
