"""
Theme management for yt-dlp GUI
"""

def get_dark_theme_stylesheet():
    """Returns the dark theme stylesheet"""
    return """
        QMainWindow, QScrollArea {
            background-color: #1e1e1e;
        }
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
            font-family: 'Segoe UI';
            font-size: 9pt;
        }
        QLabel {
            color: #ffffff;
            background-color: transparent;
        }
        QLineEdit {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            padding: 6px;
            color: #ffffff;
            selection-background-color: #0078d4;
        }
        QLineEdit:focus {
            border: 1px solid #0078d4;
        }
        QLineEdit:disabled {
            background-color: #252525;
            color: #888888;
        }
        QPushButton {
            background-color: #0078d4;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #106ebe;
        }
        QPushButton:pressed {
            background-color: #005a9e;
        }
        QPushButton:disabled {
            background-color: #3d3d3d;
            color: #888888;
        }
        QComboBox {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            padding: 5px;
            color: #ffffff;
            min-height: 20px;
        }
        QComboBox:hover {
            border: 1px solid #0078d4;
        }
        QComboBox:disabled {
            background-color: #252525;
            color: #888888;
        }
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        QComboBox::down-arrow {
            image: none;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 5px solid #ffffff;
            margin-right: 5px;
        }
        QComboBox::down-arrow:disabled {
            border-top-color: #888888;
        }
        QComboBox QAbstractItemView {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            selection-background-color: #0078d4;
            selection-color: #ffffff;
            color: #ffffff;
            outline: none;
        }
        QCheckBox {
            color: #ffffff;
            spacing: 8px;
            background-color: transparent;
        }
        QCheckBox:disabled {
            color: #888888;
        }
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border-radius: 3px;
            border: 1px solid #3d3d3d;
            background-color: #2d2d2d;
        }
        QCheckBox::indicator:hover {
            border: 1px solid #0078d4;
        }
        QCheckBox::indicator:checked {
            background-color: #0078d4;
            border-color: #0078d4;
            image: none;
        }
        QCheckBox::indicator:checked:hover {
            background-color: #106ebe;
        }
        QCheckBox::indicator:disabled {
            background-color: #252525;
            border-color: #3d3d3d;
        }
        QRadioButton {
            color: #ffffff;
            spacing: 8px;
            background-color: transparent;
        }
        QRadioButton:disabled {
            color: #888888;
        }
        QRadioButton::indicator {
            width: 16px;
            height: 16px;
            border-radius: 8px;
            border: 1px solid #3d3d3d;
            background-color: #2d2d2d;
        }
        QRadioButton::indicator:hover {
            border: 1px solid #0078d4;
        }
        QRadioButton::indicator:checked {
            background-color: #0078d4;
            border: 2px solid #0078d4;
        }
        QRadioButton::indicator:checked:hover {
            background-color: #106ebe;
            border-color: #106ebe;
        }
        QRadioButton::indicator:disabled {
            background-color: #252525;
            border-color: #3d3d3d;
        }
        QTabWidget::pane {
            border: 1px solid #3d3d3d;
            background-color: #2d2d2d;
            border-radius: 4px;
            top: -1px;
        }
        QTabBar::tab {
            background-color: #2d2d2d;
            color: #ffffff;
            padding: 8px 16px;
            border: 1px solid #3d3d3d;
            border-bottom: none;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background-color: #0078d4;
            border-color: #0078d4;
        }
        QTabBar::tab:hover:!selected {
            background-color: #3d3d3d;
        }
        QGroupBox {
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            margin-top: 12px;
            padding-top: 12px;
            font-weight: bold;
            background-color: transparent;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
            color: #ffffff;
        }
        QProgressBar {
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            text-align: center;
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QProgressBar::chunk {
            background-color: #0078d4;
            border-radius: 3px;
        }
        QScrollArea {
            border: none;
            background-color: #1e1e1e;
        }
        QFrame {
            background-color: #2d2d2d;
            border-radius: 6px;
        }
        QTextEdit {
            background-color: #1e1e1e;
            border: 1px solid #3d3d3d;
            border-radius: 4px;
            color: #ffffff;
            padding: 5px;
            selection-background-color: #0078d4;
        }
    """

def get_light_theme_stylesheet():
    """Returns the light theme stylesheet"""
    return """
        QMainWindow, QScrollArea {
            background-color: #ffffff;
        }
        QWidget {
            background-color: #ffffff;
            color: #000000;
            font-family: 'Segoe UI';
            font-size: 9pt;
        }
        QLabel {
            color: #000000;
            background-color: transparent;
        }
        QLineEdit {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            padding: 6px;
            color: #000000;
            selection-background-color: #0078d4;
        }
        QLineEdit:focus {
            border: 1px solid #0078d4;
        }
        QLineEdit:disabled {
            background-color: #f0f0f0;
            color: #666666;
        }
        QPushButton {
            background-color: #0078d4;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #106ebe;
        }
        QPushButton:pressed {
            background-color: #005a9e;
        }
        QPushButton:disabled {
            background-color: #e0e0e0;
            color: #888888;
        }
        QComboBox {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            padding: 5px;
            color: #000000;
            min-height: 20px;
        }
        QComboBox:hover {
            border: 1px solid #0078d4;
        }
        QComboBox:disabled {
            background-color: #f0f0f0;
            color: #666666;
        }
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        QComboBox::down-arrow {
            image: none;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 5px solid #000000;
            margin-right: 5px;
        }
        QComboBox::down-arrow:disabled {
            border-top-color: #666666;
        }
        QComboBox QAbstractItemView {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            selection-background-color: #0078d4;
            selection-color: #ffffff;
            color: #000000;
            outline: none;
        }
        QCheckBox {
            color: #000000;
            spacing: 8px;
            background-color: transparent;
        }
        QCheckBox:disabled {
            color: #666666;
        }
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border-radius: 3px;
            border: 1px solid #d0d0d0;
            background-color: #ffffff;
        }
        QCheckBox::indicator:hover {
            border: 1px solid #0078d4;
        }
        QCheckBox::indicator:checked {
            background-color: #0078d4;
            border-color: #0078d4;
            image: none;
        }
        QCheckBox::indicator:checked:hover {
            background-color: #106ebe;
        }
        QCheckBox::indicator:disabled {
            background-color: #f0f0f0;
            border-color: #d0d0d0;
        }
        QRadioButton {
            color: #000000;
            spacing: 8px;
            background-color: transparent;
        }
        QRadioButton:disabled {
            color: #666666;
        }
        QRadioButton::indicator {
            width: 16px;
            height: 16px;
            border-radius: 8px;
            border: 1px solid #d0d0d0;
            background-color: #ffffff;
        }
        QRadioButton::indicator:hover {
            border: 1px solid #0078d4;
        }
        QRadioButton::indicator:checked {
            background-color: #0078d4;
            border: 2px solid #0078d4;
        }
        QRadioButton::indicator:checked:hover {
            background-color: #106ebe;
            border-color: #106ebe;
        }
        QRadioButton::indicator:disabled {
            background-color: #f0f0f0;
            border-color: #d0d0d0;
        }
        QTabWidget::pane {
            border: 1px solid #d0d0d0;
            background-color: #f5f5f5;
            border-radius: 4px;
            top: -1px;
        }
        QTabBar::tab {
            background-color: #f5f5f5;
            color: #000000;
            padding: 8px 16px;
            border: 1px solid #d0d0d0;
            border-bottom: none;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background-color: #0078d4;
            border-color: #0078d4;
            color: #ffffff;
        }
        QTabBar::tab:hover:!selected {
            background-color: #e0e0e0;
        }
        QGroupBox {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            margin-top: 12px;
            padding-top: 12px;
            font-weight: bold;
            background-color: transparent;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
            color: #000000;
        }
        QProgressBar {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            text-align: center;
            background-color: #f5f5f5;
            color: #000000;
        }
        QProgressBar::chunk {
            background-color: #0078d4;
            border-radius: 3px;
        }
        QScrollArea {
            border: none;
            background-color: #ffffff;
        }
        QFrame {
            background-color: #f5f5f5;
            border-radius: 6px;
        }
        QTextEdit {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            color: #000000;
            padding: 5px;
            selection-background-color: #0078d4;
        }
    """