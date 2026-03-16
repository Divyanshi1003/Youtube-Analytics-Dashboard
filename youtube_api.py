from googleapiclient.discovery import build
import pandas as pd

API_KEY = "AIzaSyAitALkU-lw60aGC9KN8jDIWUFII4Cfvg4"

youtube = build("youtube","v3",developerKey=API_KEY)

def get_channel_data(channel_id):

    request = youtube.channels().list(
        part="snippet,statistics",
        id=channel_id
    )

    response = request.execute()

    data=[]

    for item in response["items"]:

        data.append({

            "Channel_Name":item["snippet"]["title"],
            "Subscribers":int(item["statistics"]["subscriberCount"]),
            "Views":int(item["statistics"]["viewCount"]),
            "Videos":int(item["statistics"]["videoCount"])

        })

    return pd.DataFrame(data)


def get_video_data(channel_id):

    req = youtube.search().list(
        part="snippet",
        channelId=channel_id,
        maxResults=25
    )

    res = req.execute()

    videos=[]

    for item in res["items"]:

        videos.append({

            "Title":item["snippet"]["title"],
            "Published":item["snippet"]["publishedAt"]

        })

    return pd.DataFrame(videos)