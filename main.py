from selenium import webdriver

driver = webdriver.Remote(
   command_executor='http://127.0.0.1:4444/wd/hub',
   options=webdriver.ChromeOptions()
)

driver.get("https://avisia-tools.fr/site-formation-ecommerce/")

#driver.find_element_by_id('')
#driver.ind_elements_by_class_name('')

driver.quit()