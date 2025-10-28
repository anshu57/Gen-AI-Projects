import requests
from bs4 import BeautifulSoup
import json

class NewsScraper:
    def __init__(self, sources):
        self.sources = sources

    def scrape(self):
        for source in self.sources:
            response = requests.get(source['url'])
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                news_data = soup.find_all('div', class_='other-article')
        return news_data

    def parse_articles(self, news_data):
        articles = []
        for article in news_data:
            # The headline is often in an <h2> tag within these divs
            title_tag = article.find('h2')
            if not title_tag:
                title_tag = article.find('h3')
            if title_tag and title_tag.a:
                title = title_tag.a.text.strip()
                link = title_tag.a['href']
                if title and link:
                    articles.append({'title': title, 'link': link})
        return articles

if __name__ == "__main__":
    sources = [
        {
            'url': 'https://indianexpress.com/',
            'parser': {
                'article_selector': 'article'
            }
        },
        # Add more sources as needed
    ]

    scraper = NewsScraper(sources)
    news_data = scraper.scrape()
    news_articles = scraper.parse_articles(news_data)

    with open('./news-rag-webapp/scraped_news.json', 'w') as f:
        json.dump(news_articles, f, indent=4)