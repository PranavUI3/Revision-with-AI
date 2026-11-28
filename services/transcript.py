from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):

    api = YouTubeTranscriptApi()

    try:
        fetched = api.fetch(
            video_id,
            languages=["en", "hi"]
        )

        return [
            {
                "text": snippet.text,
                "start": snippet.start
            }
            for snippet in fetched
        ]

    except Exception as error:

        print("Transcript unavailable:", error)

        return []