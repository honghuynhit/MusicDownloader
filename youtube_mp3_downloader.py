"""
Multi-threaded YouTube MP3 Downloader
A class-based implementation for downloading audio from YouTube videos
"""

import os
import threading
from queue import Queue
from typing import List, Optional
import yt_dlp
from pathlib import Path


class YouTubeMP3Downloader:
    """
    A multi-threaded downloader for converting YouTube videos to MP3 format.
    
    Attributes:
        output_dir (str): Directory where MP3 files will be saved
        num_threads (int): Number of concurrent download threads
        audio_quality (str): Audio quality (0-9, where 0 is best)
        download_queue (Queue): Thread-safe queue for URLs
        results (dict): Dictionary to store download results
    """
    
    def __init__(self, output_dir: str = "downloads", num_threads: int = 3, audio_quality: str = "0", 
                 cookies_from_browser: Optional[str] = None):
        """
        Initialize the YouTube MP3 Downloader.
        
        Args:
            output_dir: Directory to save downloaded MP3 files
            num_threads: Number of concurrent download threads (default: 3)
            audio_quality: Audio quality from 0 (best) to 9 (worst) (default: "0")
            cookies_from_browser: Browser to extract cookies from (e.g., 'chrome', 'firefox', 'edge')
        """
        self.output_dir = output_dir
        self.num_threads = num_threads
        self.audio_quality = audio_quality
        self.cookies_from_browser = cookies_from_browser
        self.download_queue = Queue()
        self.results = {}
        self.lock = threading.Lock()
        
        # Create output directory if it doesn't exist
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        
        # Configure yt-dlp options
        self.ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(self.output_dir, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': False,
            'extract_flat': False,
        }
        
        # Add cookie support if specified
        if cookies_from_browser:
            self.ydl_opts['cookiesfrombrowser'] = (cookies_from_browser,)
    
    def _download_worker(self, worker_id: int):
        """
        Worker thread function that processes URLs from the queue.
        
        Args:
            worker_id: Unique identifier for this worker thread
        """
        while True:
            url = self.download_queue.get()
            
            if url is None:  # Poison pill to stop the worker
                self.download_queue.task_done()
                break
            
            print(f"[Worker {worker_id}] Starting download: {url}")
            
            try:
                with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    title = info.get('title', 'Unknown')
                    
                    with self.lock:
                        self.results[url] = {
                            'status': 'success',
                            'title': title,
                            'worker': worker_id
                        }
                    
                    print(f"[Worker {worker_id}] ✓ Completed: {title}")
                    
            except Exception as e:
                with self.lock:
                    self.results[url] = {
                        'status': 'failed',
                        'error': str(e),
                        'worker': worker_id
                    }
                print(f"[Worker {worker_id}] ✗ Failed: {url} - {str(e)}")
            
            finally:
                self.download_queue.task_done()
    
    def download(self, urls: List[str]):
        """
        Download MP3s from a list of YouTube URLs using multiple threads.
        
        Args:
            urls: List of YouTube video URLs to download
        """
        if not urls:
            print("No URLs provided!")
            return
        
        print(f"\n{'='*60}")
        print(f"Starting multi-threaded download")
        print(f"Threads: {self.num_threads}")
        print(f"URLs to download: {len(urls)}")
        print(f"Output directory: {self.output_dir}")
        print(f"{'='*60}\n")
        
        # Clear previous results
        self.results.clear()
        
        # Add all URLs to the queue
        for url in urls:
            self.download_queue.put(url)
        
        # Create and start worker threads
        threads = []
        for i in range(self.num_threads):
            thread = threading.Thread(target=self._download_worker, args=(i+1,))
            thread.start()
            threads.append(thread)
        
        # Wait for all downloads to complete
        self.download_queue.join()
        
        # Stop all workers
        for _ in range(self.num_threads):
            self.download_queue.put(None)
        
        # Wait for all threads to finish
        for thread in threads:
            thread.join()
        
        # Print summary
        self._print_summary()
    
    def _print_summary(self):
        """Print a summary of download results."""
        print(f"\n{'='*60}")
        print("Download Summary")
        print(f"{'='*60}")
        
        success_count = sum(1 for r in self.results.values() if r['status'] == 'success')
        failed_count = sum(1 for r in self.results.values() if r['status'] == 'failed')
        
        print(f"Total: {len(self.results)}")
        print(f"Successful: {success_count}")
        print(f"Failed: {failed_count}")
        print(f"\nSuccessful downloads:")
        
        for url, result in self.results.items():
            if result['status'] == 'success':
                print(f"  ✓ {result['title']}")
        
        if failed_count > 0:
            print(f"\nFailed downloads:")
            for url, result in self.results.items():
                if result['status'] == 'failed':
                    print(f"  ✗ {url}")
                    print(f"    Error: {result['error']}")
        
        print(f"{'='*60}\n")
    
    def get_results(self) -> dict:
        """
        Get the download results.
        
        Returns:
            Dictionary containing download results for each URL
        """
        return self.results.copy()


# Example usage
if __name__ == "__main__":
    # Example YouTube URLs (replace with actual URLs)
    youtube_urls = [
        "https://www.youtube.com/watch?v=WcdqfxP2tPo",
        "https://www.youtube.com/watch?v=7VoWN_IltPk",
        "https://www.youtube.com/watch?v=z5z2ZocboAo",
    ]
    
    # Create downloader instance with 3 concurrent threads
    # Use cookies from your browser to avoid bot detection
    # Options: 'chrome', 'firefox', 'edge', 'safari', 'brave', 'opera', 'chromium'
    downloader = YouTubeMP3Downloader(
        output_dir="youtube_mp3_downloads",
        num_threads=3,
        audio_quality="0",
        cookies_from_browser="chrome"  # Change to your browser
    )
    
    # Start downloading
    downloader.download(youtube_urls)
    
    # Get results
    results = downloader.get_results()
    print("\nDetailed Results:")
    for url, result in results.items():
        print(f"{url}: {result}")