from googleapiclient.discovery import build
from config import YOUTUBE_API_KEY

def get_youtube_videos(query):
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    request = youtube.search().list(q=query, part="snippet", maxResults=3, type="video")
    response = request.execute()
    
    videos = []
    for item in response["items"]:
        videos.append({"title": item["snippet"]["title"], "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"})
    return videos