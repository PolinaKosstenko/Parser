import time
from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import re

def captcha(url, session_url):

    response = session_url.get(url)
    soup= BeautifulSoup(response.text, 'html.parser')
    links = soup.select('link[href*="captcha"]')
    if len(links) != 0:
        driver = webdriver.Chrome()
        driver.get(url)
        input("Решите капчу и нажмите Enter для продолжения...")

        selenium_cookies = driver.get_cookies()
        for cookie in selenium_cookies:
            session_url.cookies.set(
                cookie['name'], 
                cookie['value'],
                domain=cookie.get('domain'),
                path=cookie.get('path')
            )
        driver.close()    
        response = session_url.get(url)
        soup= BeautifulSoup(response.text, 'html.parser')
    
    return soup

session = requests.Session()
soupList = captcha('https://www.kinopoisk.ru/top/navigator/m_act[genre]/2/m_act[egenre]/14/m_act[is_film]/on/m_act[is_serial]/on/order/rating/#results',session)

arr = soupList.select('div.navigator li.arr a')
str = re.search(r'(.*)/(\d+)/#results', str(arr[1].get('href')))
cnt = 0
if str:
    cnt = int(str.group(2)) 


for i in range(cnt):

    links = soupList.select('div.name a[href*="/level/1"]')
    for link in links:
        href = link.get('href')
        soupFilm = captcha(f'https://www.kinopoisk.ru{href}', session)


        name = soupFilm.select_one('[itemprop="name"]')
        print(name.text)
        

        ageRate = soupFilm.select_one('span.styles_ageRate__e2CNY')
        if ageRate:
            print(ageRate.text)
        else:
            print("Неизвестно")

        directors = soupFilm.select_one('[data-test-id="directors"]')
        nameDirectors = directors.select('a[href*="/name/"]')
        if nameDirectors: 
            for nameDirector in nameDirectors:
                print(nameDirector.text)
        
        country = soupFilm.select_one('[data-test-id="countries"]')
        countryList = country.select('a[href*="/lists/movies/country"]')
        if countryList:
            for country in countryList:
                print(country.text)
        #cont = soupFilm.select_one('div a[href*="country"]')
        #print(cont.text) href="/lists/movies/country

    soupList = captcha(f'https://www.kinopoisk.ru{arr[0].get("href")}', session)    
    





