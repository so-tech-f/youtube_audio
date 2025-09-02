import yt_dlp

def download_audio(url):
    ydl_opts = {
        'outtmpl': './downloads/%(title)s.%(ext)s',
        'noplaylist': True,
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '0',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = 'https://www.youtube.com/watch?v=b77y39iqxWk&list=PLfBmRn7NucS5a9d4w7UvXcqNC1_1Wb01y&index=13'
    download_audio(url)
