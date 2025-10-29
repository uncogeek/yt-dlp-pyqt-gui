"""
Worker threads for yt-dlp GUI
Handles video info fetching and downloading in background
"""
import sys
import json
import subprocess
import time
from PyQt6.QtCore import QThread, pyqtSignal
from config import YT_DLP_EXECUTABLE


class VideoInfoThread(QThread):
    """Thread for fetching video information"""
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)
    
    def __init__(self, url, use_cookies=False, browser=None, cookie_file=None):
        super().__init__()
        self.url = url
        self.use_cookies = use_cookies
        self.browser = browser
        self.cookie_file = cookie_file
        
    def run(self):
        try:
            # Don't use --no-playlist, let it fetch playlist info if it's a playlist
            cmd = [YT_DLP_EXECUTABLE, "--dump-json", "--flat-playlist"]
            
            # Skip auth check for public playlists (fixes 429 errors)
            cmd.extend(["--extractor-args", "youtubetab:skip=authcheck"])
            
            # Add sleep to avoid rate limiting
            cmd.extend(["--sleep-requests", "1"])
            
            # Add authentication options
            if self.use_cookies and self.browser:
                cmd.extend(["--cookies-from-browser", self.browser])
            elif self.cookie_file:
                cmd.extend(["--cookies", self.cookie_file])
            
            cmd.append(self.url)
            
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True,
                encoding='utf-8',
                errors='replace',
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
            )
            
            if result.returncode == 0:
                # Parse multiple JSON objects (one per line for playlists)
                lines = result.stdout.strip().split('\n')
                
                if len(lines) > 1:
                    # It's a playlist - collect all entries
                    playlist_info = {
                        'is_playlist': True,
                        'entries': []
                    }
                    
                    for line in lines:
                        if line.strip():
                            try:
                                entry = json.loads(line)
                                playlist_info['entries'].append(entry)
                            except json.JSONDecodeError:
                                continue
                    
                    # Get the playlist title from first entry if available
                    if playlist_info['entries']:
                        first_entry = playlist_info['entries'][0]
                        playlist_info['playlist_title'] = first_entry.get('playlist_title', first_entry.get('playlist', 'Playlist'))
                        playlist_info['playlist_count'] = len(playlist_info['entries'])
                    
                    self.finished.emit(playlist_info)
                else:
                    # Single video
                    video_info = json.loads(result.stdout)
                    video_info['is_playlist'] = False
                    self.finished.emit(video_info)
            else:
                error_msg = result.stderr if result.stderr else "Unknown error occurred"
                self.error.emit(f"Failed to fetch video info:\n{error_msg}")
        except json.JSONDecodeError as e:
            self.error.emit(f"JSON decode error: {str(e)}\nMake sure {YT_DLP_EXECUTABLE} is in the same folder.")
        except FileNotFoundError:
            self.error.emit(f"{YT_DLP_EXECUTABLE} not found!\nMake sure {YT_DLP_EXECUTABLE} is in the same folder as this script.")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")


class DownloadThread(QThread):
    """Thread for downloading videos"""
    finished = pyqtSignal()
    error = pyqtSignal(str)
    progress = pyqtSignal(str)
    
    def __init__(self, cmd):
        super().__init__()
        self.cmd = cmd
        
    def run(self):
        try:
            process = subprocess.Popen(
                self.cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding='iso-8859-1',
                bufsize=1,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
            )
            
            for line in process.stdout:
                self.progress.emit(line.strip())
            
            process.wait()
            
            if process.returncode == 0:
                self.finished.emit()
            else:
                self.error.emit("Download failed. Check the console for details.")
        except FileNotFoundError:
            self.error.emit(f"{YT_DLP_EXECUTABLE} not found!\nMake sure {YT_DLP_EXECUTABLE} is in the same folder as this script.")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")