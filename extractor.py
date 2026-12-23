from yt_dlp import YoutubeDL

url = "https://www.youtube.com/watch?v=TVqgDm2sQnw"

options = {
    "format": "bv*+ba/b",
    "merge_output_format": "mp4",
    "outtmpl": "%(title)s.%(ext)s",
}

with YoutubeDL(options) as ydl:
    ydl.download([url])