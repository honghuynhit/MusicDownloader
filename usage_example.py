"""
Advanced Usage Examples for YouTube MP3 Downloader
"""

from youtube_mp3_downloader import YouTubeMP3Downloader


def example_1_basic_usage():
    """Basic usage with default settings"""
    print("\n" + "="*60)
    print("Example 1: Basic Usage")
    print("="*60)
    
    urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=9bZkp7q19f0",
    ]
    
    downloader = YouTubeMP3Downloader()
    downloader.download(urls)


def example_2_custom_settings():
    """Using custom output directory and thread count"""
    print("\n" + "="*60)
    print("Example 2: Custom Settings")
    print("="*60)
    
    urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=9bZkp7q19f0",
        "https://www.youtube.com/watch?v=kJQP7kiw5Fk",
        "https://www.youtube.com/watch?v=ZZ5LpwO-An4",
    ]
    
    downloader = YouTubeMP3Downloader(
        output_dir="my_music_collection",
        num_threads=5,  # Use 5 concurrent threads
        audio_quality="0"  # Best quality
    )
    
    downloader.download(urls)


def example_3_read_from_file():
    """Read URLs from a text file"""
    print("\n" + "="*60)
    print("Example 3: Read URLs from File")
    print("="*60)
    
    # First, create a sample URL file
    with open("urls.txt", "w") as f:
        f.write("https://www.youtube.com/watch?v=dQw4w9WgXcQ\n")
        f.write("https://www.youtube.com/watch?v=9bZkp7q19f0\n")
        f.write("https://www.youtube.com/watch?v=kJQP7kiw5Fk\n")
    
    # Read URLs from file
    with open("urls.txt", "r") as f:
        urls = [line.strip() for line in f if line.strip()]
    
    downloader = YouTubeMP3Downloader(
        output_dir="batch_downloads",
        num_threads=3
    )
    
    downloader.download(urls)


def example_4_check_results():
    """Download and check detailed results"""
    print("\n" + "="*60)
    print("Example 4: Check Results")
    print("="*60)
    
    urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=INVALID_URL_TEST",  # This will fail
    ]
    
    downloader = YouTubeMP3Downloader(output_dir="test_downloads")
    downloader.download(urls)
    
    # Get and analyze results
    results = downloader.get_results()
    
    print("\nCustom Results Analysis:")
    for url, result in results.items():
        if result['status'] == 'success':
            print(f"✓ Success: {result['title']}")
        else:
            print(f"✗ Failed: {url}")
            print(f"  Reason: {result['error']}")


def example_5_playlist_support():
    """Download from a YouTube playlist"""
    print("\n" + "="*60)
    print("Example 5: Playlist Support")
    print("="*60)
    
    # Note: yt-dlp automatically extracts videos from playlist URLs
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    downloader = YouTubeMP3Downloader(
        output_dir="playlist_downloads",
        num_threads=4
    )
    
    # For playlists, pass the playlist URL directly
    # yt-dlp will handle extracting individual video URLs
    downloader.download([playlist_url])


def interactive_mode():
    """Interactive mode - ask user for URLs"""
    print("\n" + "="*60)
    print("Interactive Mode - YouTube MP3 Downloader")
    print("="*60)
    
    urls = []
    print("\nEnter YouTube URLs (one per line, empty line to finish):")
    
    while True:
        url = input("URL: ").strip()
        if not url:
            break
        urls.append(url)
    
    if not urls:
        print("No URLs entered!")
        return
    
    num_threads = input("\nNumber of threads (default 3): ").strip()
    num_threads = int(num_threads) if num_threads else 3
    
    output_dir = input("Output directory (default 'downloads'): ").strip()
    output_dir = output_dir if output_dir else "downloads"
    
    downloader = YouTubeMP3Downloader(
        output_dir=output_dir,
        num_threads=num_threads
    )
    
    downloader.download(urls)


if __name__ == "__main__":
    # Uncomment the example you want to run
    
    # example_1_basic_usage()
    # example_2_custom_settings()
    # example_3_read_from_file()
    # example_4_check_results()
    # example_5_playlist_support()
    # interactive_mode()
    
    print("\nUncomment the example you want to run in the main block!")
    print("Available examples:")
    print("  - example_1_basic_usage()")
    print("  - example_2_custom_settings()")
    print("  - example_3_read_from_file()")
    print("  - example_4_check_results()")
    print("  - example_5_playlist_support()")
    print("  - interactive_mode()")