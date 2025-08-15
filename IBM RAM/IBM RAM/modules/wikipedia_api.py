import requests

def get_wikipedia_summary(query):
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return {"title": data.get("title"), "summary": data.get("extract"), "url": data.get("content_urls", {}).get("desktop", {}).get("page")}
    return None