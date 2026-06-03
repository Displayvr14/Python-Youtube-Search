# YouTube Searcher

A simple Python script that searches YouTube for videos, collects available English transcripts, and saves the results to a CSV-style output file.

## Features

- Search YouTube by keyword
- Limit the number of videos processed
- Collect video metadata including title, URL, channel, and duration
- Download available English transcripts
- Record transcript status and errors for each video
- Save results in a spreadsheet-friendly file
- Adds a delay between videos to help avoid rate limiting

## Requirements

- Python 3.8 or newer
- Git
- The Python packages listed in `requirements.txt`

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/YoutubeSearcher.git
cd YoutubeSearcher
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Open `YoutubeSearch.py` and edit the search settings near the top of the file:

```python
SEARCH_QUERY = "your search terms"
MAX_VIDEOS = 50
DELAY_BETWEEN_VIDEOS = 2
```

Then run the script:

```bash
python YoutubeSearch.py
```

The script will:

1. Search YouTube for the query you entered.
2. Collect matching video information.
3. Try to fetch an English transcript for each video.
4. Save the results to an output file named from your search query.

## Output

The output file includes these columns:

| Column | Description |
| --- | --- |
| `video_id` | YouTube video ID |
| `title` | Video title |
| `url` | Full YouTube video URL |
| `channel` | Channel or uploader name |
| `duration` | Video duration, when available |
| `status` | Transcript result status |
| `transcript` | Transcript text, when available |
| `error` | Error message, if transcript collection failed |

Possible transcript statuses include:

- `success`
- `no_subtitles`
- `no_transcript`
- `unavailable`
- `error`

## Notes

Some videos may not have transcripts available. This is normal, especially if subtitles are disabled, unavailable, or not provided in English.

Keep `DELAY_BETWEEN_VIDEOS` above `1` second to reduce the chance of being rate limited by YouTube.

## Dependencies

This project uses:

- `yt-dlp`
- `tqdm`
- `youtube-transcript-api`

## License

No license has been added yet. Add one before publishing if you want others to use, modify, or share this project.
