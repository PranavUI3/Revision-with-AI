from yt_dlp import YoutubeDL

def get_playlist_videos(playlist_url):

    options = {
        "quiet": True,
        "extract_flat": True,
        "skip_download": True
    }

    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(
            playlist_url,
            download=False
        )

    videos = []

    for entry in info.get("entries", []):

        if not entry:
            continue

        videos.append({
            "video_id": entry["id"],
            "title": entry["title"]
        })

    return videos