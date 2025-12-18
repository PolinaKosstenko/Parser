import time
from bs4 import BeautifulSoup
import requests
import json
import re

from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions

options = EdgeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
# options.add_argument('--headless')

# driver = webdriver.Edge(options=options)
# page = driver.get('https://www.imdb.com/search/title/?title_type=feature')
# time.sleep(2) https://www.imdb.com/search/title/?title_type=feature
page = requests.get('https://www.imdb.com/search/title/?title_type=feature&genres=fantasy&role=nm0000136',
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    ).text

soup = BeautifulSoup(page,  'html.parser')
links = soup.select('a[href*="sr_t"]')
movies = []

for i, link in enumerate(links):
    href = link['href']
    page = requests.get(
        f'https://www.imdb.com/{href}',
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        ).text
    soup = BeautifulSoup(page,  'html.parser')
    # title = soup.find('span', attrs={'class': 'hero__primary-text'})

    title = soup.select('span[class="hero__primary-text"]')
    movie_title = title[0].text if title else "Неизвестно"
        
    year = soup.select('a[href$="ref_=tt_ov_rdat"]')
    movie_year = year[0].text if year else "Неизвестно"

    time = soup.select('ul[class="ipc-inline-list ipc-inline-list--show-dividers sc-16bda17f-3 hWEpYq baseAlt baseAlt"]')
    li_element = time[-1].text if time else "Неизвестно"
    time_match = re.search(r'\d+h\s*\d+m', li_element)
    movie_time = time_match.group() if time_match else "Неизвестно"

    rating = soup.select('span[class="sc-4dc495c1-1 lbQcRY"]')
    movie_rating = rating[0].text if rating else "Рейтинг отсутствует"

    movie_age_rate = "Неизвестно"
    if (len(time) > 0 and len(time[0].contents) > 1):
        movie_age_rate = time[0].contents[1].text
    
    movies.append({
            'id': i + 1,
            'title': movie_title,
            'year': movie_year,
            'time': movie_time,
            'rating': movie_rating,
            'moive_age_rate': movie_age_rate
        })
    
with open("movies.json", "w", encoding='utf-8') as file:
    json.dump(movies, file, ensure_ascii=False, indent=2)

