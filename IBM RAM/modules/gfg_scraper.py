import requests
from bs4 import BeautifulSoup

def get_gfg_articles(query):
    """
    Scrapes GeeksforGeeks to get articles related to the given query.

    Args:
        query (str): The search keyword.

    Returns:
        list: A list of dictionaries containing 'title', 'url', and 'summary'.
    """
    base_url = "https://www.geeksforgeeks.org/search/?q="
    search_url = f"{base_url}{query.replace(' ', '+')}"  # Format query for URL
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    try:
        response = requests.get(search_url, headers=headers)
        if response.status_code != 200:
            return f"Error: Unable to fetch articles (Status Code {response.status_code})"

        soup = BeautifulSoup(response.text, "html.parser")

        articles = []
        article_tags = soup.find_all("article")  # Find article elements

        for article in article_tags:
            title_tag = article.find("h2", class_="entry-title")
            link_tag = title_tag.find("a") if title_tag else None
            description_tag = article.find("div", class_="entry-content")

            if title_tag and link_tag:
                title = title_tag.text.strip()
                url = link_tag["href"]
                summary = description_tag.text.strip() if description_tag else "No summary available."

                articles.append({"title": title, "url": url, "summary": summary})

        return articles if articles else "No articles found for this topic."

    except Exception as e:
        return f"Error fetching articles: {str(e)}"

