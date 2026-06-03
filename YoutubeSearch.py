import csv
import time
from yt_dlp import YoutubeDL
from tqdm import tqdm
from youtube_transcript_api import YouTubeTranscriptApi

from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
)


# SEARCH SETTINGS

SEARCH_QUERY = ""                       # THIS IS WHAT YOUR SEARCHING
MAX_VIDEOS = 50                         # MAX VIDEOS IT CAN FIND
DELAY_BETWEEN_VIDEOS = 2                # KEEP THIS ABOVE 1 SO YOUTUBE DOESN'T RATE LIMIT YOU



OUTPUT_FILE = SEARCH_QUERY.replace(" ", "_") + "Search.cvs"

def search_youtube(query: str, max_results: int):
    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
        "skip_download": True,
        "ignoreerrors": True,
    }

    search_url = f"ytsearch{max_results}:{query}"

    with YoutubeDL(ydl_opts) as ydl:
        result = ydl.extract_info(search_url, download=False)

    videos = []

    for entry in result.get("entries", []):
        if not entry:
            continue

        video_id = entry.get("id")
        if not video_id:
            continue

        videos.append({
            "video_id": video_id,
            "title": entry.get("title", ""),
            "url": f"https://www.youtube.com/watch?v={video_id}",
            "channel": entry.get("channel") or entry.get("uploader") or "",
            "duration": entry.get("duration") or "",
        })

    # remove duplicates
    seen = set()
    unique = []

    for v in videos:
        if v["video_id"] not in seen:
            seen.add(v["video_id"])
            unique.append(v)

    return unique


def get_transcript(video_id: str):
    """
    Robust transcript fetcher (fixed for modern youtube-transcript-api versions)
    """

    try:
        transcript = YouTubeTranscriptApi.get_transcript(
            video_id,
            languages=["en", "en-US", "en-GB"]
        )

        text = " ".join(
            item["text"].replace("\n", " ")
            for item in transcript
        )

        return {
            "status": "success",
            "transcript": text,
            "error": ""
        }

    except TranscriptsDisabled:
        return {
            "status": "no_subtitles",
            "transcript": "",
            "error": "Transcripts disabled"
        }

    except NoTranscriptFound:
        return {
            "status": "no_transcript",
            "transcript": "",
            "error": "No transcript found"
        }

    except VideoUnavailable:
        return {
            "status": "unavailable",
            "transcript": "",
            "error": "Video unavailable"
        }

    except Exception as e:
        return {
            "status": "error",
            "transcript": "",
            "error": str(e)
        }


def main():
    print(f"Searching YouTube for: {SEARCH_QUERY}")
    videos = search_youtube(SEARCH_QUERY, MAX_VIDEOS)

    print(f"Found {len(videos)} videos")
    print(f"Writing to {OUTPUT_FILE}")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "video_id",
                "title",
                "url",
                "channel",
                "duration",
                "status",
                "transcript",
                "error",
            ],
        )

        writer.writeheader()

        for video in tqdm(videos, desc="Processing videos"):
            result = get_transcript(video["video_id"])

            writer.writerow({
                "video_id": video["video_id"],
                "title": video["title"],
                "url": video["url"],
                "channel": video["channel"],
                "duration": video["duration"],
                "status": result["status"],
                "transcript": result["transcript"],
                "error": result["error"],
            })

            time.sleep(DELAY_BETWEEN_VIDEOS)

    print("Done!")


if __name__ == "__main__":
    main()