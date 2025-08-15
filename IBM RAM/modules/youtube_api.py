from googleapiclient.discovery import build
from config import YOUTUBE_API_KEY

def get_youtube_videos(query):
    """Fetch only educational YouTube videos related to the query."""
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

    # Modify query to prioritize educational content
    search_query = f"{query} tutorial OR course OR lesson OR learning OR education"
    
    request = youtube.search().list(
        q=search_query,
        part="snippet",
        maxResults=10,  # Fetch more results to filter better
        type="video",
        videoCategoryId="27",  # YouTube category ID for "Education"
        order="relevance"
    )
    
    response = request.execute()
    
    videos = []
    for item in response.get("items", []):
        title = item["snippet"]["title"]
        video_id = item["id"]["videoId"]
        channel = item["snippet"]["channelTitle"]

        # Filter out non-educational content manually
        if any(kw in title.lower() for kw in ["tutorial", "course", "lesson", "learning", "education"]):
            videos.append({
                "title": title,
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "channel": channel
            })

    # Return at least one fallback result if nothing matches
    return videos if videos else [{"title": "No relevant videos found.", "url": "#", "channel": ""}]