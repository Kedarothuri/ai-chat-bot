from bs4 import BeautifulSoup

def get_educational_articles(query):
    search_url = f"https://www.geeksforgeeks.org/?s={query}"
    response = requests.get(search_url)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    articles = []
    
    for article in soup.find_all("div", class_="entry-content")[:5]:  # Get top 5 articles
        title = article.find("a").text.strip()
        url = article.find("a")["href"]
        articles.append({"title": title, "url": url})

    return articles