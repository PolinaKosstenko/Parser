import time
from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC



options = ChromeOptions()
#options.add_experimental_option('excludeSwitches', ['enable-logging'])
#options.add_argument('--headless')

driver = webdriver.Chrome(options=options)
#page = driver.get('https://www.kinopoisk.ru/top/navigator/m_act[genre]/14/order/rating/#results')
page = driver.get('https://www.kinopoisk.ru/top/navigator/m_act[genre]/2/m_act[egenre]/14/m_act[is_film]/on/m_act[is_serial]/on/order/rating/#results')
input("Решите капчу и нажмите Enter для продолжения...")

page = driver.page_source

soup = BeautifulSoup(page,  'html.parser')
links = soup.select('.name a')

for link in links:
    #print(link)
    href = link['href']
    driver.get(f'https://www.kinopoisk.ru{href}')
    WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, 'body'))
            )
    elements = driver.find_elements(By.CSS_SELECTOR, "[itemprop='name']")
    for element in elements:
        print(element.text)

print(1)
print(2)
    #page = requests.get(
        #f'https://www.kinopoisk.ru{href}',
        #headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        #).text
    #soup = BeautifulSoup(page,  'html.parser')
    #titles = soup.select('a[class=styles_linkDark__cT_iW styles_link__gw947]')
    #print(titles[0].text)
