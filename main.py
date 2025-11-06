# # Avisia Web Traffic

# ## Start browser
import logging
import random
from os import environ as env
from pathlib import Path
from time import perf_counter

import pandas as pd
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By

import toolbox as toolbox

## Import env variable
load_dotenv()

# Import actions
pd.set_option('display.max_colwidth', None)
base_path = Path('parameter files')

homepage_actions = pd.read_json(base_path / 'homepage_actions.json')        # Homepage
category_actions = pd.read_json(base_path / 'category_actions.json')        # Category page
productpage_actions = pd.read_json(base_path / 'productpage_actions.json')  # Product Page
connexion_actions = pd.read_json(base_path / 'connexion_actions.json')      # Connexion Page
pagesnav_actions = pd.read_json(base_path / 'pagesnav_actions.json')        # Navigation accross pages
conversion_actions = pd.read_json(base_path / 'conversion_actions.json')    # Cart, Modal and Product Pages parameters
cart_actions = pd.read_json(base_path / 'cart_actions.json')                # Cart actions
user_informations = pd.read_json(base_path / 'user_informations.json')      # User information

## COMPILATION #################

# Driver
if env['WEBDRIVER_TYPE'] == "FIREFOX":
    remote_webdriver = webdriver.FirefoxOptions
    local_webdriver = webdriver.Firefox
else:
    remote_webdriver = webdriver.ChromeOptions
    local_webdriver = webdriver.Chrome
    
if env['WEBDRIVER_REMOTE']:
    driver = webdriver.Remote(
        command_executor=env['WEBDRIVER_HOST'], # 'http://host.docker.internal:4444/wd/hub'
        options=remote_webdriver()
    )
else:
    driver = local_webdriver(env['WEBDRIVER_HOST'])

driver.implicitly_wait(2) # seconds
driver.get("https://formation-ecommerce.avisia.fr")

# Init
pagesnav_actions_file=pagesnav_actions

# Parameters
size = user_informations.loc[0, 'size']
email = user_informations.loc[0, 'email']
password = user_informations.loc[0, 'password']
account = user_informations.loc[0, 'account']=='True'
gender = user_informations.loc[0, 'gender']
firstname = user_informations.loc[0, 'firstname']
lastname = user_informations.loc[0, 'lastname']
birthdate = user_informations.loc[0, 'birthdate']
address = user_informations.loc[0, 'address']
postcode = str(user_informations.loc[0, 'postcode'])
city = user_informations.loc[0, 'city']

# Page Nav
npage = 1
next = "continue"
elapsed = 0

# User behavior profiles for realistic traffic simulation
user_profiles = [
    {'name': 'bouncer', 'weight': 0.20, 'max_pages': random.randint(1, 3), 'conversion': 0.0},
    {'name': 'browser', 'weight': 0.50, 'max_pages': random.randint(4, 15), 'conversion': 0.05},
    {'name': 'buyer', 'weight': 0.30, 'max_pages': random.randint(5, 25), 'conversion': 0.40}
]

# Select profile for this session
profile = random.choices(user_profiles, weights=[p['weight'] for p in user_profiles])[0]
max_pages = profile['max_pages']
will_convert = random.random() < profile['conversion']

# Configure logging
logging.basicConfig(filename='logs/navigation.log', level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')

# Navigation
start = perf_counter()
logging.info(f"NAVIGATION START - User profile: {profile['name']}, Max pages: {max_pages}, Will convert: {will_convert}")
while (next == "continue") and (elapsed < 480) and (npage <= max_pages):
    try:
        page,actions,parameters = toolbox.FileSelector(driver,pagesnav_actions_file,conversion_actions)
        
        logging.info("Page" + str(npage) + " - NEXT ACTION : Continue on page " + page)
        if page == 'Homepage':
            toolbox.HomepageNavigation(driver,vars()[actions],email,password)
        elif page == 'Category':
            toolbox.CategoryPageNavigation(driver,vars()[actions],email,password)
        elif page == 'ProductPage':
            toolbox.ProductPageNavigation(driver,vars()[actions],parameters,size,email,password)
        elif page == 'Modal':
            toolbox.ModalNavigation(driver,parameters,size)
        elif page == 'Cart':
            toolbox.CartNavigation(driver,vars()[actions],parameters,email,password)
        elif page == 'ConfirmAddToCart':
            toolbox.ConfirmAddToCartNavigation(driver,parameters)
        elif page == 'OrderPage':
            if will_convert:
                toolbox.CheckoutNavigation(driver,account,gender,firstname,lastname,email,password,birthdate,address,postcode,city)
            else:
                # Cart abandoned at checkout (realistic user behavior)
                next = "end"
                logging.info(f"Cart abandoned at checkout (User profile: {profile['name']}) >> NAVIGATION END")
                break
        elif page == 'Connexion':
            toolbox.ConnexionNavigation(driver,vars()[actions],account,email,password,gender,firstname,lastname,birthdate)
        elif page == 'Account':
            # Go back on homepage
            driver.find_element(By.CSS_SELECTOR, "#_desktop_logo > a > img").click()
            
    except Exception as e:
        logging.error(f'An error occurred: {e}')

    driver.implicitly_wait(3)
    if page == 'OrderConfirmation':
        next = "end"
        logging.info(f"Order confirmed (User profile: {profile['name']}) >> NAVIGATION END")
        break
    else:
        next = "continue"
        npage+=1
        end = perf_counter()
        elapsed = (end - start)
        continue

# Log reason for navigation end
if npage > max_pages:
    logging.info(f"Max pages reached ({npage-1}/{max_pages}) - User profile: {profile['name']} >> NAVIGATION END")
elif elapsed >= 480:
    logging.info(f"Timeout reached ({elapsed:.0f}s) - User profile: {profile['name']} >> NAVIGATION END")
elif page != 'OrderConfirmation' and next == "end":
    logging.info(f"Session ended early - Pages visited: {npage-1}, User profile: {profile['name']} >> NAVIGATION END")

driver.quit()