"""
Configuration file for yt-dlp GUI
All settings can be changed here for easy customization
"""
import os

# Application Settings
APP_NAME = "yt-dlp Downloader"
APP_VERSION = "2.0"

# Window Settings
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 750
WINDOW_MIN_WIDTH = 1200
WINDOW_MIN_HEIGHT = 700

# Default Paths
DEFAULT_DOWNLOAD_PATH = os.path.expanduser("~/Downloads")
SETTINGS_FILE = "settings.json"
YT_DLP_EXECUTABLE = "yt-dlp.exe"

# Thumbnail Settings
THUMBNAIL_WIDTH = 320
THUMBNAIL_HEIGHT = 180

# Theme Colors
DARK_THEME = {
    'background': '#1e1e1e',
    'surface': '#2d2d2d',
    'border': '#3d3d3d',
    'text': '#ffffff',
    'text_secondary': '#888888',
    'primary': '#0078d4',
    'primary_hover': '#106ebe',
    'primary_pressed': '#005a9e',
    'disabled': '#252525',
}

LIGHT_THEME = {
    'background': '#ffffff',
    'surface': '#f5f5f5',
    'border': '#d0d0d0',
    'text': '#000000',
    'text_secondary': '#666666',
    'primary': '#0078d4',
    'primary_hover': '#106ebe',
    'primary_pressed': '#005a9e',
    'disabled': '#e0e0e0',
}

# Default Settings
DEFAULT_SETTINGS = {
    'output_path': DEFAULT_DOWNLOAD_PATH,
    'download_type': 'video',  # 'video' or 'audio'
    'video_quality': 'best',
    'audio_quality': '0',
    'playlist_mode': False,
    'use_cookies': False,
    'browser': 'chrome',
    'cookie_file': '',
    'use_proxy': False,
    'proxy': '',
    'use_rate_limit': False,
    'rate_limit': '1M',
    'download_subs': False,
    'sub_lang': 'en',
    'embed_metadata': True,
    'embed_thumbnail': True,
    'playlist_start': '',
    'playlist_end': '',
    'theme': 'dark',  # 'dark' or 'light'
    'save_settings': False,
}

# Quality Options
VIDEO_QUALITIES = [
    ("Best Available", "best"),
    ("1080p", "1080"),
    ("720p", "720"),
    ("480p", "480"),
    ("360p", "360")
]

AUDIO_QUALITIES = [
    ("Best (320kbps)", "0"),
    ("High (256kbps)", "256K"),
    ("Medium (192kbps)", "192K"),
    ("Low (128kbps)", "128K")
]

# Browser Options
BROWSERS = ["chrome", "firefox", "edge", "brave", "opera"]

# Font Settings
FONT_FAMILY = "Segoe UI"
TITLE_FONT_SIZE = 16
SECTION_FONT_SIZE = 11
NORMAL_FONT_SIZE = 9