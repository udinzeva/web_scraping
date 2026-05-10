import requests
import bs4
import lxml

url = 'https://habr.com/ru/articles/'

response = requests.get(url)

with open('index.html', 'w', encoding='utf-8') as file:
    file.write(response.text)

soup = bs4.BeautifulSoup(response.text, 'lxml')
articles = soup.find_all('article')

keywords = ['дизайн', 'фото', 'web', 'python']

for article in articles:

    title = article.find('h2').get_text()

    link_tag = article.find('h2').find('a')
    full_link = 'https://habr.com' + link_tag['href']

    time_tag = article.find('time').get_text()

    article_text = article.get_text()

    if any (keyword in article_text for keyword in keywords):
        print(f'{time_tag} - {title} - {full_link}')

