# MusicDownloader# YouTube MP3 Downloader (Multi-threaded)

A robust, class-based Python application for downloading audio from YouTube videos and converting them to MP3 format using multiple threads for improved performance.

## Features

- ✅ **Multi-threaded downloads** - Download multiple videos simultaneously
- ✅ **Class-based design** - Clean, maintainable, and reusable code
- ✅ **Thread-safe operations** - Uses locks and queues for safe concurrent execution
- ✅ **High-quality audio** - Configurable audio quality settings
- ✅ **Progress tracking** - Real-time status updates for each download
- ✅ **Error handling** - Robust error handling with detailed error messages
- ✅ **Result tracking** - Keep track of successful and failed downloads
- ✅ **Playlist support** - Download entire playlists at once

## Requirements

- Python 3.7+
- yt-dlp
- FFmpeg (must be installed on your system)

## Installation

### 1. Install FFmpeg

**On Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**On macOS:**
```bash
brew install ffmpeg
```

**On Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

Or install directly:
```bash
pip install yt-dlp
```

## Usage

### Basic Usage

```python
from youtube_mp3_downloader import YouTubeMP3Downloader

# List of YouTube URLs
urls = [
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "https://www.youtube.com/watch?v=9bZkp7q19f0",
    "https://www.youtube.com/watch?v=kJQP7kiw5Fk",
]

# Create downloader instance
downloader = YouTubeMP3Downloader()

# Start downloading
downloader.download(urls)
```

### Custom Configuration

```python
downloader = YouTubeMP3Downloader(
    output_dir="my_music",      # Custom output directory
    num_threads=5,              # Use 5 concurrent threads
    audio_quality="0"           # Best quality (0-9)
)

downloader.download(urls)
```

### Read URLs from File

```python
# Create a text file with one URL per line
with open("urls.txt", "r") as f:
    urls = [line.strip() for line in f if line.strip()]

downloader = YouTubeMP3Downloader()
downloader.download(urls)
```

### Check Results

```python
downloader = YouTubeMP3Downloader()
downloader.download(urls)

# Get detailed results
results = downloader.get_results()

for url, result in results.items():
    if result['status'] == 'success':
        print(f"✓ {result['title']}")
    else:
        print(f"✗ {url} - {result['error']}")
```

## Class Documentation

### YouTubeMP3Downloader

#### Constructor Parameters

- `output_dir` (str): Directory where MP3 files will be saved (default: "downloads")
- `num_threads` (int): Number of concurrent download threads (default: 3)
- `audio_quality` (str): Audio quality from 0 (best) to 9 (worst) (default: "0")

#### Methods

- `download(urls: List[str])`: Download MP3s from a list of YouTube URLs
- `get_results() -> dict`: Get download results for all processed URLs

#### Attributes

- `results`: Dictionary containing download status for each URL
- `output_dir`: Output directory path
- `num_threads`: Number of worker threads
- `audio_quality`: Audio quality setting

## How It Works

1. **Queue System**: URLs are added to a thread-safe queue
2. **Worker Threads**: Multiple worker threads pull URLs from the queue
3. **Download & Convert**: Each worker downloads video and converts to MP3
4. **Result Tracking**: Results are stored in a thread-safe dictionary
5. **Synchronization**: All threads wait for queue completion before finishing

## Performance Tips

1. **Optimal Thread Count**: Use 3-5 threads for best performance
   - Too many threads may cause rate limiting
   - Too few threads underutilize your connection

2. **Audio Quality**: Balance quality and file size
   - "0" = Best quality, larger files
   - "5" = Good balance
   - "9" = Lowest quality, smaller files

3. **Batch Processing**: Download in batches if you have many URLs
   - Process 10-20 URLs at a time for stability

## Troubleshooting

### "FFmpeg not found" error
- Install FFmpeg and ensure it's in your system PATH

### Downloads are slow
- Check your internet connection
- Reduce number of threads
- YouTube may be rate limiting

### Import errors
- Ensure yt-dlp is installed: `pip install yt-dlp`
- Check Python version: Python 3.7+ required

## Example Output

```
============================================================
Starting multi-threaded download
Threads: 3
URLs to download: 5
Output directory: downloads
============================================================

[Worker 1] Starting download: https://www.youtube.com/watch?v=...
[Worker 2] Starting download: https://www.youtube.com/watch?v=...
[Worker 3] Starting download: https://www.youtube.com/watch?v=...
[Worker 1] ✓ Completed: Never Gonna Give You Up
[Worker 2] ✓ Completed: Bohemian Rhapsody
...

============================================================
Download Summary
============================================================
Total: 5
Successful: 5
Failed: 0

Successful downloads:
  ✓ Never Gonna Give You Up
  ✓ Bohemian Rhapsody
  ✓ Despacito
  ...
============================================================
```

## Advanced Examples

See `usage_examples.py` for more advanced usage patterns including:
- Reading URLs from files
- Playlist downloads
- Interactive mode
- Custom result processing

## License

This project is for educational purposes. Please respect YouTube's Terms of Service and copyright laws.

## Disclaimer

This tool is for personal use only. Downloading copyrighted content without permission may violate YouTube's Terms of Service and copyright laws in your jurisdiction.