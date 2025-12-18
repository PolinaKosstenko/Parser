import time
from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def captcha(url):
    driver.get(url)
    input("Решите капчу и нажмите Enter для продолжения...")

    selenium_cookies = driver.get_cookies()
    session = requests.Session()
    for cookie in selenium_cookies:
        session.cookies.set(
            cookie['name'], 
            cookie['value'],
            domain=cookie.get('domain'),
            path=cookie.get('path')
        )
    response = session.get(url)
    soup= BeautifulSoup(response.text, 'html.parser')
    return soup



options = ChromeOptions()
#options.add_experimental_option('excludeSwitches', ['enable-logging'])
#options.add_argument('--headless')

driver = webdriver.Chrome(options=options)
#page = driver.get('https://www.kinopoisk.ru/top/navigator/m_act[genre]/14/order/rating/#results')
driver.get('https://www.kinopoisk.ru/top/navigator/m_act[genre]/2/m_act[egenre]/14/m_act[is_film]/on/m_act[is_serial]/on/order/rating/#results')
input("Решите капчу и нажмите Enter для продолжения...")

# page = driver.page_source

selenium_cookies = driver.get_cookies()
session = requests.Session()
for cookie in selenium_cookies:
    session.cookies.set(
        cookie['name'], 
        cookie['value'],
        domain=cookie.get('domain'),
        path=cookie.get('path')
    )
response = session.get('https://www.kinopoisk.ru/top/navigator/m_act[genre]/2/m_act[egenre]/14/m_act[is_film]/on/m_act[is_serial]/on/order/rating/#results')
# достала ссылки на фильмы

#print(response.text)


soupList= BeautifulSoup(response.text, 'html.parser')
links = soupList.select('div.name a[href*="/level/1"]')

if len(links) == 0: 
    soupList = captcha('https://www.kinopoisk.ru/top/navigator/m_act[genre]/2/m_act[egenre]/14/m_act[is_film]/on/m_act[is_serial]/on/order/rating/#results')
    links = soupList.select('div.name a[href*="/level/1"]')
    #with open("page.html", "w", encoding='utf-8') as file:
    #    file.write(soupList.prettify())

  
href = links[0].get('href')#первый элемент
a = session.get(f'https://www.kinopoisk.ru{href}').text
soupFilm = BeautifulSoup(a,  'html.parser')


name = soupFilm.select_one('[itemprop="name"]')
if name:
    print(name.text)
else:
    soupFilm = captcha(f'https://www.kinopoisk.ru{href}')
    name = soupFilm.select_one('[itemprop="name"]')
    print(name.text)

#ageRate = soupList.select_one('span[data-tid="eb6be89"]')
#if ageRate: print(ageRate.text)


with open("page2.html", "w", encoding='utf-8') as file:
    file.write(soupFilm.prettify())
