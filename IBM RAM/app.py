from flask import Flask, request, render_template
from modules.wikipedia_api import get_wikipedia_summary
from modules.youtube_api import get_youtube_videos
from modules.gfg_scraper import get_gfg_articles  # Ensure this module is correct

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/results")
def results():
    query = request.args.get("query")

    # Get Wikipedia summary
    wiki_summary = get_wikipedia_summary(query)

    # Get YouTube videos
    youtube_videos = get_youtube_videos(query)

    # Get related articles (GeeksforGeeks)
    articles = get_gfg_articles(query)

    # Debugging: Print results in terminal
    print(f"Query: {query}")
    print(f"Wikipedia Summary: {wiki_summary[:200]}...")  # First 200 chars
    print(f"YouTube Videos: {youtube_videos}")
    print(f"Related Articles: {articles}")

    return render_template(
        "result.html",
        query=query,
        wiki_summary=wiki_summary,
        youtube_videos=youtube_videos,
        articles=articles  # Unified name for related articles
    )

if __name__ == "__main__":
    app.run(debug=True)