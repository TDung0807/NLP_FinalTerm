from googleapiclient.discovery import build
import pandas as pd

API_KEY = "AIzaSyCZxGzxx8Lg2vVZWQHsnqRLuzVY_7arGgk"  
youtube = build("youtube", "v3", developerKey=API_KEY)

video_ids = [
    "ep4U3To3LRU",
    "EpBPFJCZfwQ",
    "DtI94XoswPk",
    "Me_Wwne_FfI",
    "tF8nTlXTsRQ",
    "d--zeZq-jbg",
    "8G1vC-hJjjc",
    "BvGUyOU-WBY",
    "tV8pPxh21vM",
    "E3IAvLud8V0",
    "kuLodZVZT-o",
    "Y3dXzyk0QZ8"
]

all_comments = []

def get_comments(video_id):
    comments = []
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100,
        textFormat="plainText"
    )

    while request:
        response = request.execute()
        for item in response["items"]:
            comment_text = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(comment_text)
        request = youtube.commentThreads().list_next(request, response)

    return comments


for vid in video_ids:
    print(f"Getting comments from video: {vid}")
    try:
        comments = get_comments(vid)
        all_comments.extend(comments)
        print(f"Get {len(comments)} comments from video {vid}")
    except Exception as e:
        print(f"Error {vid}: {e}")

df = pd.DataFrame({"text": all_comments})
df.to_csv("youtube_comments_final_term.csv", index=False, encoding="utf-8-sig")