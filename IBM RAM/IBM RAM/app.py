from flask import Flask, request, render_template
from wikipedia_api import get_wikipedia_summary
from youtube_api import get_youtube_videos
from scraper import get_educational_articles

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = {}
    if request.method == "POST":
        query = request.form["query"]
        results["wikipedia"] = get_wikipedia_summary(query)
        results["youtube"] = get_youtube_videos(query)
        results["articles"] = get_educational_articles(query)
    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
