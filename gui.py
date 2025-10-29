import sys
import os
import json
import urllib.request
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                              QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                              QComboBox, QCheckBox, QRadioButton, QButtonGroup,
                              QTabWidget, QFileDialog, QMessageBox, QProgressBar,
                              QGroupBox, QFrame, QTextEdit, QScrollArea)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QFont

# Import from our modules
from config import *
from themes import get_dark_theme_stylesheet, get_light_theme_stylesheet
from threads import VideoInfoThread, DownloadThread


class YTDLPGui(QMainWindow):
    def __init__(self):
        super().__init__()
        self.video_info = None
        self.thumbnail_pixmap = None
        self.current_settings = DEFAULT_SETTINGS.copy()
        self.load_settings()
        self.init_ui()
        self.apply_saved_settings()
        
    def init_ui(self):
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
        
        # Set window size and constraints
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        self.center_window()
        
        # Apply theme
        self.apply_theme(self.current_settings['theme'])
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Title
        title = QLabel(APP_NAME)
        title.setFont(QFont(FONT_FAMILY, TITLE_FONT_SIZE, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        
        # URL Section
        main_layout.addWidget(self.create_url_section())
        
        # Two columns: Video Info and Download Options
        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(10)
        
        # Left column: Video Information (now scrollable)
        self.info_widget = self.create_info_section()
        self.info_widget.setMaximumWidth(450)
        columns_layout.addWidget(self.info_widget)
        
        # Right column: Download Options
        options_widget = self.create_options_section()
        columns_layout.addWidget(options_widget, 1)
        
        main_layout.addLayout(columns_layout)
        
        # Download Button
        main_layout.addWidget(self.create_download_section())
        
        # Status Bar
        main_layout.addWidget(self.create_status_section())
        
    def center_window(self):
        """Center the window on the screen"""
        screen = QApplication.primaryScreen().geometry()
        window_geometry = self.frameGeometry()
        center_point = screen.center()
        window_geometry.moveCenter(center_point)
        self.move(window_geometry.topLeft())
        
    def apply_theme(self, theme):
        """Apply selected theme"""
        if theme == 'dark':
            self.setStyleSheet(get_dark_theme_stylesheet())
        else:
            self.setStyleSheet(get_light_theme_stylesheet())
        
    def create_url_section(self):
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        label = QLabel("Video URL")
        label.setFont(QFont(FONT_FAMILY, SECTION_FONT_SIZE, QFont.Weight.Bold))
        layout.addWidget(label)
        
        url_layout = QHBoxLayout()
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Enter YouTube video or playlist URL...")
        url_layout.addWidget(self.url_input)
        
        self.info_btn = QPushButton("Get Info")
        self.info_btn.setMinimumWidth(100)
        self.info_btn.clicked.connect(self.get_video_info)
        url_layout.addWidget(self.info_btn)
        
        layout.addLayout(url_layout)
        return frame
        
    def create_info_section(self):
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        label = QLabel("Video Information")
        label.setFont(QFont(FONT_FAMILY, SECTION_FONT_SIZE, QFont.Weight.Bold))
        layout.addWidget(label)
        
        # Thumbnail
        self.thumbnail_label = QLabel()
        self.thumbnail_label.setFixedSize(THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT)
        self.thumbnail_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.thumbnail_label.setStyleSheet("background-color: #1e1e1e; border: 1px solid #3d3d3d; border-radius: 4px;")
        self.thumbnail_label.setText("No video loaded")
        layout.addWidget(self.thumbnail_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Scrollable info area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setMaximumHeight(300)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        # Widget inside scroll area
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setContentsMargins(0, 5, 0, 0)
        scroll_layout.setSpacing(8)
        
        # Info text widget (using QTextEdit for rich text)
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setMaximumHeight(280)
        self.info_text.setPlaceholderText("Video information will appear here...")
        scroll_layout.addWidget(self.info_text)
        
        scroll_area.setWidget(scroll_widget)
        layout.addWidget(scroll_area)
        
        return frame
        
    def create_options_section(self):
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        label = QLabel("Download Options")
        label.setFont(QFont(FONT_FAMILY, SECTION_FONT_SIZE, QFont.Weight.Bold))
        layout.addWidget(label)
        
        # Tab widget with compact tabs
        tabs = QTabWidget()
        tabs.setMaximumHeight(400)
        tabs.addTab(self.create_general_tab(), "General")
        tabs.addTab(self.create_quality_tab(), "Quality")
        tabs.addTab(self.create_auth_tab(), "Auth")
        tabs.addTab(self.create_advanced_tab(), "Advanced")
        tabs.addTab(self.create_preferences_tab(), "Preferences")
        
        layout.addWidget(tabs)
        return frame
        
    def create_general_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Download type
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("Type:"))
        
        self.video_radio = QRadioButton("Video")
        self.video_radio.setChecked(True)
        self.audio_radio = QRadioButton("Audio (MP3)")
        
        type_layout.addWidget(self.video_radio)
        type_layout.addWidget(self.audio_radio)
        type_layout.addStretch()
        layout.addLayout(type_layout)
        
        # Playlist
        self.playlist_check = QCheckBox("Download as Playlist")
        layout.addWidget(self.playlist_check)
        
        # Playlist range
        playlist_layout = QHBoxLayout()
        playlist_layout.addWidget(QLabel("Playlist Range:"))
        playlist_layout.addWidget(QLabel("Start:"))
        self.playlist_start_input = QLineEdit()
        self.playlist_start_input.setMaximumWidth(60)
        self.playlist_start_input.setPlaceholderText("1")
        playlist_layout.addWidget(self.playlist_start_input)
        
        playlist_layout.addWidget(QLabel("End:"))
        self.playlist_end_input = QLineEdit()
        self.playlist_end_input.setMaximumWidth(60)
        self.playlist_end_input.setPlaceholderText("10")
        playlist_layout.addWidget(self.playlist_end_input)
        playlist_layout.addStretch()
        layout.addLayout(playlist_layout)
        
        # Output folder
        layout.addWidget(QLabel("Output Folder:"))
        folder_layout = QHBoxLayout()
        self.output_input = QLineEdit(self.current_settings['output_path'])
        folder_layout.addWidget(self.output_input)
        
        browse_btn = QPushButton("Browse")
        browse_btn.clicked.connect(self.browse_folder)
        folder_layout.addWidget(browse_btn)
        layout.addLayout(folder_layout)
        
        layout.addStretch()
        return widget
        
    def create_quality_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Video quality
        layout.addWidget(QLabel("Video Quality:"))
        self.quality_group = QButtonGroup(self)
        
        for i, (text, value) in enumerate(VIDEO_QUALITIES):
            radio = QRadioButton(text)
            radio.setProperty("value", value)
            self.quality_group.addButton(radio, i)
            layout.addWidget(radio)
            if i == 0:
                radio.setChecked(True)
        
        layout.addSpacing(10)
        
        # Audio quality
        layout.addWidget(QLabel("Audio Quality (for MP3):"))
        self.audio_quality_group = QButtonGroup(self)
        
        for i, (text, value) in enumerate(AUDIO_QUALITIES):
            radio = QRadioButton(text)
            radio.setProperty("value", value)
            self.audio_quality_group.addButton(radio, i)
            layout.addWidget(radio)
            if i == 0:
                radio.setChecked(True)
        
        layout.addStretch()
        return widget
        
    def create_auth_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Browser cookies
        self.use_cookies_check = QCheckBox("Use Browser Cookies")
        self.use_cookies_check.toggled.connect(self.on_cookies_toggled)
        layout.addWidget(self.use_cookies_check)
        
        browser_layout = QHBoxLayout()
        browser_layout.addWidget(QLabel("Browser:"))
        self.browser_combo = QComboBox()
        self.browser_combo.addItems(BROWSERS)
        self.browser_combo.setEnabled(False)
        browser_layout.addWidget(self.browser_combo)
        browser_layout.addStretch()
        layout.addLayout(browser_layout)
        
        layout.addSpacing(10)
        
        # Cookie file
        self.use_cookie_file_check = QCheckBox("Use Cookie File")
        self.use_cookie_file_check.toggled.connect(self.on_cookie_file_toggled)
        layout.addWidget(self.use_cookie_file_check)
        
        file_layout = QHBoxLayout()
        self.cookie_file_input = QLineEdit()
        self.cookie_file_input.setPlaceholderText("Select cookie file...")
        self.cookie_file_input.setEnabled(False)
        file_layout.addWidget(self.cookie_file_input)
        
        self.cookie_browse_btn = QPushButton("Browse")
        self.cookie_browse_btn.clicked.connect(self.browse_cookie_file)
        self.cookie_browse_btn.setEnabled(False)
        file_layout.addWidget(self.cookie_browse_btn)
        layout.addLayout(file_layout)
        
        layout.addSpacing(10)
        
        # Proxy
        self.use_proxy_check = QCheckBox("Use Proxy")
        self.use_proxy_check.toggled.connect(self.on_proxy_toggled)
        layout.addWidget(self.use_proxy_check)
        
        self.proxy_input = QLineEdit()
        self.proxy_input.setPlaceholderText("http://proxy:8080 or socks5://127.0.0.1:1080")
        self.proxy_input.setEnabled(False)
        layout.addWidget(self.proxy_input)
        
        layout.addStretch()
        return widget
    
    def on_cookies_toggled(self, checked):
        self.browser_combo.setEnabled(checked)
        if checked:
            self.use_cookie_file_check.setChecked(False)
    
    def on_cookie_file_toggled(self, checked):
        self.cookie_file_input.setEnabled(checked)
        self.cookie_browse_btn.setEnabled(checked)
        if checked:
            self.use_cookies_check.setChecked(False)
    
    def on_proxy_toggled(self, checked):
        self.proxy_input.setEnabled(checked)
        
    def create_advanced_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Subtitles
        self.download_subs_check = QCheckBox("Download Subtitles")
        self.download_subs_check.toggled.connect(self.on_subs_toggled)
        layout.addWidget(self.download_subs_check)
        
        lang_layout = QHBoxLayout()
        lang_layout.addWidget(QLabel("Language:"))
        self.sub_lang_input = QLineEdit("en")
        self.sub_lang_input.setMaximumWidth(80)
        self.sub_lang_input.setEnabled(False)
        lang_layout.addWidget(self.sub_lang_input)
        lang_layout.addStretch()
        layout.addLayout(lang_layout)
        
        layout.addSpacing(10)
        
        # Metadata
        self.embed_metadata_check = QCheckBox("Embed Metadata")
        self.embed_metadata_check.setChecked(True)
        layout.addWidget(self.embed_metadata_check)
        
        self.embed_thumbnail_check = QCheckBox("Embed Thumbnail (Audio)")
        self.embed_thumbnail_check.setChecked(True)
        layout.addWidget(self.embed_thumbnail_check)
        
        layout.addSpacing(10)
        
        # Rate limit
        self.use_rate_limit_check = QCheckBox("Limit Download Speed")
        self.use_rate_limit_check.toggled.connect(self.on_rate_limit_toggled)
        layout.addWidget(self.use_rate_limit_check)
        
        rate_layout = QHBoxLayout()
        self.rate_limit_input = QLineEdit("1M")
        self.rate_limit_input.setMaximumWidth(80)
        self.rate_limit_input.setEnabled(False)
        rate_layout.addWidget(self.rate_limit_input)
        rate_layout.addWidget(QLabel("(e.g., 1M = 1MB/s, 500K = 500KB/s)"))
        rate_layout.addStretch()
        layout.addLayout(rate_layout)
        
        layout.addStretch()
        return widget
    
    def on_subs_toggled(self, checked):
        self.sub_lang_input.setEnabled(checked)
    
    def on_rate_limit_toggled(self, checked):
        self.rate_limit_input.setEnabled(checked)
    
    def create_preferences_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Save settings checkbox
        self.save_settings_check = QCheckBox("Save settings for next time")
        self.save_settings_check.setChecked(self.current_settings['save_settings'])
        layout.addWidget(self.save_settings_check)
        
        layout.addSpacing(10)
        
        # Theme selection
        theme_group = QGroupBox("Theme")
        theme_layout = QVBoxLayout()
        
        self.theme_group = QButtonGroup(self)
        
        self.dark_theme_radio = QRadioButton("Dark Theme")
        self.dark_theme_radio.setProperty("value", "dark")
        self.theme_group.addButton(self.dark_theme_radio, 0)
        theme_layout.addWidget(self.dark_theme_radio)
        
        self.light_theme_radio = QRadioButton("Light Theme")
        self.light_theme_radio.setProperty("value", "light")
        self.theme_group.addButton(self.light_theme_radio, 1)
        theme_layout.addWidget(self.light_theme_radio)
        
        # Set current theme
        if self.current_settings['theme'] == 'dark':
            self.dark_theme_radio.setChecked(True)
        else:
            self.light_theme_radio.setChecked(True)
        
        # Connect theme change
        self.dark_theme_radio.toggled.connect(self.on_theme_changed)
        self.light_theme_radio.toggled.connect(self.on_theme_changed)
        
        theme_group.setLayout(theme_layout)
        layout.addWidget(theme_group)
        
        layout.addSpacing(10)
        
        # Save/Reset buttons
        btn_layout = QHBoxLayout()
        
        save_btn = QPushButton("Save Settings Now")
        save_btn.clicked.connect(self.save_settings_manually)
        btn_layout.addWidget(save_btn)
        
        reset_btn = QPushButton("Reset to Defaults")
        reset_btn.clicked.connect(self.reset_settings)
        btn_layout.addWidget(reset_btn)
        
        layout.addLayout(btn_layout)
        
        # Info label
        info_label = QLabel("Saved settings include: output path, quality preferences, "
                           "authentication options, and theme.")
        info_label.setWordWrap(True)
        info_label.setStyleSheet("color: #888888; font-size: 8pt;")
        layout.addWidget(info_label)
        
        layout.addStretch()
        return widget
    
    def on_theme_changed(self):
        """Handle theme change"""
        if self.dark_theme_radio.isChecked():
            self.apply_theme('dark')
            self.current_settings['theme'] = 'dark'
        else:
            self.apply_theme('light')
            self.current_settings['theme'] = 'light'
        
    def create_download_section(self):
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        layout.addStretch()
        
        self.download_btn = QPushButton("Download")
        self.download_btn.setMinimumWidth(180)
        self.download_btn.setMinimumHeight(40)
        self.download_btn.setFont(QFont(FONT_FAMILY, 10, QFont.Weight.Bold))
        self.download_btn.clicked.connect(self.start_download)
        layout.addWidget(self.download_btn)
        
        layout.addStretch()
        
        return frame
        
    def create_status_section(self):
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setMaximumHeight(8)
        layout.addWidget(self.progress_bar)
        
        # Console output (compact)
        self.console_output = QTextEdit()
        self.console_output.setMaximumHeight(80)
        self.console_output.setReadOnly(True)
        self.console_output.setPlaceholderText("Download progress will appear here...")
        layout.addWidget(self.console_output)
        
        return frame
    
    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Output Folder")
        if folder:
            folder = folder.replace('\\', '/')
            self.output_input.setText(folder)
            
    def browse_cookie_file(self):
        file, _ = QFileDialog.getOpenFileName(self, "Select Cookie File", "", "Text Files (*.txt);;All Files (*.*)")
        if file:
            file = file.replace('\\', '/')
            self.cookie_file_input.setText(file)
    
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists(SETTINGS_FILE):
                with open(SETTINGS_FILE, 'r') as f:
                    saved_settings = json.load(f)
                    if saved_settings.get('save_settings', False):
                        self.current_settings.update(saved_settings)
        except Exception as e:
            print(f"Error loading settings: {e}")
    
    def apply_saved_settings(self):
        """Apply loaded settings to UI"""
        try:
            # Download type
            if self.current_settings['download_type'] == 'audio':
                self.audio_radio.setChecked(True)
            else:
                self.video_radio.setChecked(True)
            
            # Quality
            for button in self.quality_group.buttons():
                if button.property("value") == self.current_settings['video_quality']:
                    button.setChecked(True)
                    break
            
            for button in self.audio_quality_group.buttons():
                if button.property("value") == self.current_settings['audio_quality']:
                    button.setChecked(True)
                    break
            
            # Checkboxes
            self.playlist_check.setChecked(self.current_settings['playlist_mode'])
            self.use_cookies_check.setChecked(self.current_settings['use_cookies'])
            self.use_proxy_check.setChecked(self.current_settings['use_proxy'])
            self.use_rate_limit_check.setChecked(self.current_settings['use_rate_limit'])
            self.download_subs_check.setChecked(self.current_settings['download_subs'])
            self.embed_metadata_check.setChecked(self.current_settings['embed_metadata'])
            self.embed_thumbnail_check.setChecked(self.current_settings['embed_thumbnail'])
            
            # Text inputs
            self.proxy_input.setText(self.current_settings['proxy'])
            self.rate_limit_input.setText(self.current_settings['rate_limit'])
            self.sub_lang_input.setText(self.current_settings['sub_lang'])
            self.playlist_start_input.setText(self.current_settings['playlist_start'])
            self.playlist_end_input.setText(self.current_settings['playlist_end'])
            
            # Browser
            index = self.browser_combo.findText(self.current_settings['browser'])
            if index >= 0:
                self.browser_combo.setCurrentIndex(index)
            
            # Cookie file
            if self.current_settings['cookie_file']:
                self.cookie_file_input.setText(self.current_settings['cookie_file'])
                self.use_cookie_file_check.setChecked(True)
            
        except Exception as e:
            print(f"Error applying settings: {e}")
    
    def save_settings_manually(self):
        """Save settings when button clicked"""
        self.collect_and_save_settings()
        QMessageBox.information(self, "Success", "Settings saved successfully!")
    
    def collect_and_save_settings(self):
        """Collect current settings and save to file"""
        try:
            self.current_settings['output_path'] = self.output_input.text().replace('\\', '/')
            self.current_settings['download_type'] = 'audio' if self.audio_radio.isChecked() else 'video'
            self.current_settings['video_quality'] = self.quality_group.checkedButton().property("value")
            self.current_settings['audio_quality'] = self.audio_quality_group.checkedButton().property("value")
            self.current_settings['playlist_mode'] = self.playlist_check.isChecked()
            self.current_settings['use_cookies'] = self.use_cookies_check.isChecked()
            self.current_settings['browser'] = self.browser_combo.currentText()
            self.current_settings['cookie_file'] = self.cookie_file_input.text().replace('\\', '/')
            self.current_settings['use_proxy'] = self.use_proxy_check.isChecked()
            self.current_settings['proxy'] = self.proxy_input.text()
            self.current_settings['use_rate_limit'] = self.use_rate_limit_check.isChecked()
            self.current_settings['rate_limit'] = self.rate_limit_input.text()
            self.current_settings['download_subs'] = self.download_subs_check.isChecked()
            self.current_settings['sub_lang'] = self.sub_lang_input.text()
            self.current_settings['embed_metadata'] = self.embed_metadata_check.isChecked()
            self.current_settings['embed_thumbnail'] = self.embed_thumbnail_check.isChecked()
            self.current_settings['playlist_start'] = self.playlist_start_input.text()
            self.current_settings['playlist_end'] = self.playlist_end_input.text()
            self.current_settings['save_settings'] = self.save_settings_check.isChecked()
            
            if self.save_settings_check.isChecked():
                with open(SETTINGS_FILE, 'w') as f:
                    json.dump(self.current_settings, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def reset_settings(self):
        """Reset all settings to defaults"""
        reply = QMessageBox.question(self, "Reset Settings", 
                                     "Are you sure you want to reset all settings to defaults?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.current_settings = DEFAULT_SETTINGS.copy()
            self.apply_saved_settings()
            try:
                if os.path.exists(SETTINGS_FILE):
                    os.remove(SETTINGS_FILE)
            except:
                pass
            QMessageBox.information(self, "Success", "Settings reset to defaults!")
    
    def get_video_info(self):
        url = self.url_input.text().strip()
        if not url:
            QMessageBox.warning(self, "Warning", "Please enter a video URL")
            return
        
        # Get authentication settings
        use_cookies = self.use_cookies_check.isChecked()
        browser = self.browser_combo.currentText() if use_cookies else None
        cookie_file = self.cookie_file_input.text() if self.use_cookie_file_check.isChecked() else None
            
        self.status_label.setText("Fetching video information...")
        self.progress_bar.setRange(0, 0)  # Indeterminate
        self.info_btn.setEnabled(False)
        
        self.info_thread = VideoInfoThread(url, use_cookies, browser, cookie_file)
        self.info_thread.finished.connect(self.on_info_received)
        self.info_thread.error.connect(self.on_info_error)
        self.info_thread.start()
        
    def format_duration(self, seconds):
        """Format duration in seconds to readable format"""
        if not seconds:
            return "N/A"
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        if hours > 0:
            return f"{hours}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes}:{secs:02d}"
        
    def on_info_received(self, info):
        self.video_info = info
        
        # Check if it's a playlist
        if info.get('is_playlist', False):
            # Display playlist information
            entries = info.get('entries', [])
            playlist_title = info.get('playlist_title', 'Playlist')
            total_videos = info.get('playlist_count', len(entries))
            
            # Build HTML formatted text
            html_text = f"<h3 style='color: #0078d4;'>📋 Playlist: {playlist_title}</h3>"
            html_text += f"<p><b>Total: {total_videos} videos</b></p>"
            html_text += "<hr>"
            
            for i, entry in enumerate(entries, 1):
                title = entry.get('title', 'N/A')
                duration = entry.get('duration', 0)
                duration_str = self.format_duration(duration)
                uploader = entry.get('uploader', entry.get('channel', 'N/A'))
                
                html_text += f"<p><b>Video {i} of {total_videos}:</b><br>"
                html_text += f"<b>Title:</b> {title}<br>"
                html_text += f"<b>Duration:</b> {duration_str}<br>"
                html_text += f"<b>Uploader:</b> {uploader}</p>"
                
                if i < total_videos:
                    html_text += "<hr style='border: 1px dashed #3d3d3d;'>"
            
            self.info_text.setHtml(html_text)
            
            # Load thumbnail from first video if available
            if entries and entries[0].get('thumbnail'):
                thumbnail_url = entries[0].get('thumbnail')
                try:
                    data = urllib.request.urlopen(thumbnail_url).read()
                    pixmap = QPixmap()
                    pixmap.loadFromData(data)
                    scaled_pixmap = pixmap.scaled(THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT, 
                                                 Qt.AspectRatioMode.KeepAspectRatio, 
                                                 Qt.TransformationMode.SmoothTransformation)
                    self.thumbnail_label.setPixmap(scaled_pixmap)
                    self.thumbnail_pixmap = scaled_pixmap
                except Exception as e:
                    print(f"Error loading thumbnail: {e}")
                    self.thumbnail_label.setText("Playlist thumbnail\nunavailable")
            else:
                self.thumbnail_label.setText(f"Playlist\n{total_videos} videos")
            
        else:
            # Single video - display normal information
            title = info.get('title', 'N/A')
            duration = info.get('duration', 0)
            duration_str = self.format_duration(duration)
            uploader = info.get('uploader', 'N/A')
            views = info.get('view_count', 0)
            views_str = f"{views:,}" if views else "N/A"
            
            html_text = f"<p><b>Title:</b> {title}</p>"
            html_text += f"<p><b>Duration:</b> {duration_str}</p>"
            html_text += f"<p><b>Uploader:</b> {uploader}</p>"
            html_text += f"<p><b>Views:</b> {views_str}</p>"
            
            self.info_text.setHtml(html_text)
            
            # Load thumbnail
            thumbnail_url = info.get('thumbnail')
            if thumbnail_url:
                try:
                    data = urllib.request.urlopen(thumbnail_url).read()
                    pixmap = QPixmap()
                    pixmap.loadFromData(data)
                    scaled_pixmap = pixmap.scaled(THUMBNAIL_WIDTH, THUMBNAIL_HEIGHT, 
                                                 Qt.AspectRatioMode.KeepAspectRatio, 
                                                 Qt.TransformationMode.SmoothTransformation)
                    self.thumbnail_label.setPixmap(scaled_pixmap)
                    self.thumbnail_pixmap = scaled_pixmap
                except Exception as e:
                    print(f"Error loading thumbnail: {e}")
        
        self.status_label.setText("Video information loaded")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.info_btn.setEnabled(True)
        
    def on_info_error(self, error):
        QMessageBox.critical(self, "Error", error)
        self.status_label.setText("Error fetching video info")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.info_btn.setEnabled(True)
        
    def start_download(self):
        url = self.url_input.text().strip()
        if not url:
            QMessageBox.warning(self, "Warning", "Please enter a video URL")
            return
            
        # Build command
        cmd = [YT_DLP_EXECUTABLE]
        
        # Output template
        output_path = self.output_input.text().replace('\\', '/')
        if self.playlist_check.isChecked():
            output_template = f"{output_path}/%(playlist_index)s - %(title)s.%(ext)s"
        else:
            output_template = f"{output_path}/%(title)s.%(ext)s"
        cmd.extend(["-o", output_template])
        
        # Download type
        if self.audio_radio.isChecked():
            audio_quality = self.audio_quality_group.checkedButton().property("value")
            cmd.extend(["-x", "--audio-format", "mp3", "--audio-quality", audio_quality])
            if self.embed_thumbnail_check.isChecked():
                cmd.append("--embed-thumbnail")
        else:
            quality = self.quality_group.checkedButton().property("value")
            if quality == "best":
                cmd.extend(["-f", "bv*+ba/best"])
            else:
                cmd.extend(["-f", f"bv*[height<={quality}]+ba/best[height<={quality}]"])
        
        # Authentication
        if self.use_cookies_check.isChecked():
            cmd.extend(["--cookies-from-browser", self.browser_combo.currentText()])
        elif self.use_cookie_file_check.isChecked() and self.cookie_file_input.text():
            cmd.extend(["--cookies", self.cookie_file_input.text().replace('\\', '/')])
        
        # Network
        if self.use_proxy_check.isChecked() and self.proxy_input.text():
            cmd.extend(["--proxy", self.proxy_input.text()])
        if self.use_rate_limit_check.isChecked() and self.rate_limit_input.text():
            cmd.extend(["-r", self.rate_limit_input.text()])
        
        # Advanced
        if self.download_subs_check.isChecked():
            cmd.extend(["--write-subs", "--sub-langs", self.sub_lang_input.text()])
        if self.embed_metadata_check.isChecked():
            cmd.append("--embed-metadata")
        
        # Playlist options
        if self.playlist_check.isChecked():
            if self.playlist_start_input.text():
                cmd.extend(["--playlist-start", self.playlist_start_input.text()])
            if self.playlist_end_input.text():
                cmd.extend(["--playlist-end", self.playlist_end_input.text()])
        else:
            cmd.append("--no-playlist")
        
        cmd.append(url)
        
        # Clear console
        self.console_output.clear()
        
        # Start download
        self.status_label.setText("Downloading...")
        self.progress_bar.setRange(0, 0)
        self.download_btn.setEnabled(False)
        
        self.download_thread = DownloadThread(cmd)
        self.download_thread.finished.connect(self.on_download_finished)
        self.download_thread.error.connect(self.on_download_error)
        self.download_thread.progress.connect(self.on_download_progress)
        self.download_thread.start()
        
    def on_download_finished(self):
        self.status_label.setText("Download completed successfully!")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(100)
        self.download_btn.setEnabled(True)
        self.console_output.append("\n✓ Download completed!")
        QMessageBox.information(self, "Success", "Download completed successfully!")
        
    def on_download_error(self, error):
        self.status_label.setText("Download failed")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.download_btn.setEnabled(True)
        self.console_output.append(f"\n✗ Error: {error}")
        QMessageBox.critical(self, "Error", error)
        
    def on_download_progress(self, message):
        # Update console with progress messages
        self.console_output.append(message)
        # Auto-scroll to bottom
        scrollbar = self.console_output.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
        # Try to parse progress percentage
        if "%" in message:
            try:
                # Extract percentage from messages like "[download] 45.3% of 10.5MiB"
                parts = message.split()
                for i, part in enumerate(parts):
                    if part.endswith("%"):
                        percentage = float(part.rstrip("%"))
                        self.progress_bar.setRange(0, 100)
                        self.progress_bar.setValue(int(percentage))
                        break
            except:
                pass
    
    def closeEvent(self, event):
        """Save settings on close if enabled"""
        if self.save_settings_check.isChecked():
            self.collect_and_save_settings()
        event.accept()


def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    
    window = YTDLPGui()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()