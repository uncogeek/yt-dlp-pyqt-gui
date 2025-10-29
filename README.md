# 📥 yt-dlp GUI Downloader v2.0

A modern, feature-rich **graphical user interface** for [yt-dlp](https://github.com/yt-dlp/yt-dlp) with persistent settings, theme customization, and an optimized layout for laptop screens.

> **⚠️ Important Note:**  
> This project is a GUI wrapper for **yt-dlp**. All video downloading functionality is provided by [yt-dlp](https://github.com/yt-dlp/yt-dlp).  
> **Full credit** for the core downloading capabilities belongs to the yt-dlp project and its contributors.  
> This GUI simply provides a user-friendly interface to access yt-dlp's features.

---

## 📸 Screenshot

![yt-dlp GUI Screenshot](https://raw.githubusercontent.com/uncogeek/yt-dlp-pyqt-gui/main/screenshot.png)

---

## 🎯 About This Project

**yt-dlp GUI** is a PyQt6-based graphical interface that makes video downloading easier and more accessible. Instead of using command-line arguments, you can:

- ✅ Preview video information with thumbnails
- ✅ Select quality options visually
- ✅ Save your preferences for future use
- ✅ Switch between dark and light themes
- ✅ Monitor download progress in real-time

**This project does NOT include video downloading code.** It relies entirely on the excellent [yt-dlp](https://github.com/yt-dlp/yt-dlp) project for all downloading operations.

---

## 📁 Project Structure

```
yt-dlp-gui/
├── gui.py              # Main application (run this)
├── config.py           # Configuration settings
├── themes.py           # Theme management (dark/light)
├── threads.py          # Background worker threads
├── yt-dlp.exe          # yt-dlp executable (required - download separately)
├── settings.json       # Saved preferences (auto-generated)
└── README.md           # This file
```

---

## 🚀 Quick Start

### 1️⃣ **Install Python Requirements**
```bash
pip install PyQt6
```

### 2️⃣ **Download yt-dlp**
- **Download `yt-dlp.exe`** from: [yt-dlp releases](https://github.com/yt-dlp/yt-dlp/releases)
- Place `yt-dlp.exe` in the **same folder** as `gui.py`
- **Linux/macOS users:** Download the appropriate binary for your OS

### 3️⃣ **Run the Application**
```bash
python gui.py
```

---

## ✨ Features (v2.0)

### 🎨 **User Interface**
- **Side-by-side layout:** Video Information | Download Options
- **Optimized for 15-inch laptops** (1400×750 default, fully responsive)
- **Large thumbnail preview** (320×180)
- **No scrolling required** – everything visible at once

### 💾 **Persistent Settings**
- **Auto-save preferences** when enabled
- **Remembers:** paths, quality, authentication, theme
- **Manual save option** available in Preferences tab
- **Reset to defaults** with one click

### 🌗 **Theme System**
- **Dark Theme** (default) – easy on the eyes
- **Light Theme** – for bright environments
- **Instant theme switching** from Preferences tab
- **Theme persists** across sessions

### 🔧 **Advanced Features**
- ✅ **Playlist support** with range selection (start/end)
- ✅ **Video & Audio downloads** (MP3 audio extraction)
- ✅ **Quality selection:** Best, 1080p, 720p, 480p, 360p
- ✅ **Audio quality:** 320kbps, 256kbps, 192kbps, 128kbps
- ✅ **Authentication:** Browser cookies or cookie files
- ✅ **Proxy support** for geo-restrictions
- ✅ **Subtitle downloads** with language selection
- ✅ **Metadata embedding** (title, artist, thumbnail)
- ✅ **Speed limiting** for bandwidth management
- ✅ **Real-time progress** tracking in console

### 🛠️ **Modular Architecture**
- **`config.py`** – Change all settings in one place
- **`themes.py`** – Customize colors and styles
- **`threads.py`** – Background operations
- **`gui.py`** – Main UI logic

---

## 📖 Usage Guide

### 🎬 **Basic Download**
1. Paste video URL in the text field
2. Click **"Get Info"** to preview video details
3. Choose quality and download options
4. Click **"Download"**

### 📋 **Download Playlist**
1. Check **"Download as Playlist"**
2. Optionally set range (Start: 1, End: 10)
3. Files will be numbered automatically (e.g., `1 - Video Title.mp4`)

### 🔐 **Using Authentication**
**For age-restricted or private videos:**
- Enable **"Use Browser Cookies"** and select your browser
- OR use a **cookie file** exported from your browser extension

### 🌐 **Proxy Settings**
1. Go to **"Auth"** tab
2. Enable **"Use Proxy"**
3. Enter proxy URL (e.g., `socks5://127.0.0.1:1080`)

### 💾 **Saving Settings**
1. Go to **"Preferences"** tab
2. Check **"Save settings for next time"**
3. Settings auto-save when you close the app
4. OR click **"Save Settings Now"** to save immediately

### 🌓 **Changing Theme**
1. Go to **"Preferences"** tab
2. Select **"Dark Theme"** or **"Light Theme"**
3. Theme changes instantly
4. Enable **"Save settings"** to keep theme across restarts

---

## 🎨 Customization Guide (for Developers)

### 🖼️ **Changing Window Size**
Edit `config.py`:
```python
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 750
WINDOW_MIN_WIDTH = 1200
WINDOW_MIN_HEIGHT = 700
```

### 📐 **Changing Thumbnail Size**
Edit `config.py`:
```python
THUMBNAIL_WIDTH = 320
THUMBNAIL_HEIGHT = 180
```

### 🎨 **Changing Colors**
Edit `config.py` – `DARK_THEME` or `LIGHT_THEME` dictionaries:
```python
DARK_THEME = {
    'background': '#1e1e1e',
    'primary': '#0078d4',  # Change accent color
    # ... more colors
}
```

### 🖌️ **Customizing Theme Styles**
Edit `themes.py` to modify complete stylesheets for each theme.

### 📊 **Adding New Quality Options**
Edit `config.py`:
```python
VIDEO_QUALITIES = [
    ("4K", "2160"),  # Add 4K option
    ("Best Available", "best"),
    # ... existing options
]
```

### ⚙️ **Changing Default Settings**
Edit `config.py` – `DEFAULT_SETTINGS` dictionary:
```python
DEFAULT_SETTINGS = {
    'output_path': 'C:/MyVideos',  # Change default download path
    'theme': 'light',               # Change default theme
    # ... more defaults
}
```

---

## 📝 Settings File Format

`settings.json` example:
```json
{
    "output_path": "C:/Downloads",
    "download_type": "video",
    "video_quality": "best",
    "audio_quality": "0",
    "theme": "dark",
    "save_settings": true,
    "use_cookies": false,
    "browser": "chrome"
}
```

---

## 🎯 Features Overview

| Feature | Tab | Description |
|---------|-----|-------------|
| Video/Audio Selection | General | Choose video or MP3 audio |
| Playlist Mode | General | Download entire playlists |
| Output Path | General | Specify download location |
| Video Quality | Quality | Best, 1080p, 720p, 480p, 360p |
| Audio Quality | Quality | 320kbps, 256kbps, 192kbps, 128kbps |
| Browser Cookies | Auth | Access age-restricted videos |
| Cookie File | Auth | Use exported cookies |
| Proxy Support | Auth | Bypass geo-restrictions |
| Subtitles | Advanced | Download video subtitles |
| Metadata | Advanced | Embed video information |
| Speed Limit | Advanced | Limit download speed |
| Theme Selection | Preferences | Dark or Light mode |
| Save Settings | Preferences | Remember preferences |

---

## ❓ Troubleshooting

### 🚫 **"yt-dlp.exe not found"**
- Ensure `yt-dlp.exe` is in the **same folder** as `gui.py`
- Download from: [yt-dlp releases](https://github.com/yt-dlp/yt-dlp/releases)

### 💾 **Settings Not Saving**
- Check **"Save settings for next time"** in Preferences tab
- Verify the app has **write permissions** in its folder

### 🌓 **Theme Not Changing**
- Click the theme radio button in **Preferences** tab
- If not working, delete `settings.json` and restart

### 📂 **Path Errors**
- Use forward slashes: `C:/Users/Name/Downloads`
- OR use the **Browse** button
- Avoid spaces in paths when possible

### ⚠️ **Download Fails**
- Try using **browser cookies** for age-restricted videos
- Check your **internet connection**
- Use a **proxy** if video is geo-blocked
- Verify URL is correct and video is available

---

## 🛠️ Development Tips

### 🧪 **Testing Changes**
1. Modify `config.py` for quick setting changes
2. Restart the app to see changes
3. Delete `settings.json` to test default values

### ➕ **Adding New Features**
1. Add UI elements in `gui.py` → `create_*_tab()` methods
2. Add default values in `config.py` → `DEFAULT_SETTINGS`
3. Add save/load logic in `gui.py` → `collect_and_save_settings()` and `apply_saved_settings()`

### 🐛 **Debugging**
- Check console output for errors
- Use print statements in `gui.py`
- Thread errors appear in download console

---

## 📄 License

**MIT License**

This GUI wrapper is released under the MIT License. You are free to use, modify, and distribute this software.

**However, please note:**
- **yt-dlp** (the underlying download tool) has its own license
- Respect [yt-dlp's license and terms](https://github.com/yt-dlp/yt-dlp#license)
- This project does **NOT** include yt-dlp – you must download it separately
- All video downloading functionality is provided by yt-dlp

---

## 🙏 Credits & Acknowledgments

- **Full credit to [yt-dlp](https://github.com/yt-dlp/yt-dlp)** – This project would not exist without their incredible work
- **yt-dlp contributors** – Thank you for maintaining such a powerful tool
- This GUI is merely a wrapper to make yt-dlp more accessible to users who prefer graphical interfaces

---

## 🤝 Contributing

This is a modular project – feel free to:
- ✅ Customize `config.py` for your needs
- ✅ Add new themes in `themes.py`
- ✅ Extend functionality in `gui.py`
- ✅ Submit pull requests with improvements
- ✅ Report bugs and suggest features

---

## 📞 Support

- **For yt-dlp functionality issues:** [yt-dlp GitHub Issues](https://github.com/yt-dlp/yt-dlp/issues)
- **For GUI-specific issues:** Check console output for error messages or open an issue on this repository

---

## 🔗 Useful Links

- **yt-dlp Project:** https://github.com/yt-dlp/yt-dlp
- **yt-dlp Documentation:** https://github.com/yt-dlp/yt-dlp#readme
- **yt-dlp Releases:** https://github.com/yt-dlp/yt-dlp/releases

---

**Made with ❤️ to make video downloading easier**  
*A GUI wrapper for the amazing yt-dlp project*

---

## 📋 TODO / Future Enhancements

- [ ] Add download history tracking
- [ ] Implement batch URL processing
- [ ] Add format preview before download
- [ ] Create installer packages (Windows/macOS/Linux)
- [ ] Add update checker for yt-dlp
- [ ] Support for download scheduling

---

**⭐ If you find this GUI useful, please star the repository and consider supporting the [yt-dlp project](https://github.com/yt-dlp/yt-dlp)!**
