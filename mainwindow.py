
from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                               QListWidget, QLabel, QTextBrowser, QSplitter, QFrame, 
                               QGraphicsDropShadowEffect)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QColor, QPalette, QIcon

from history_data import python_history

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("The History of Python")
        self.resize(1000, 700)
        
        # Setup main font
        self.font_family = "Segoe UI"
        self.setFont(QFont(self.font_family, 10))

        # Main layout container
        central_widget = QWidget()
        central_widget.setStyleSheet("background-color: #f5f7fa;")  # Light grey background for the whole app
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- Left Panel: Sidebar ---
        self.sidebar_frame = QFrame()
        self.sidebar_frame.setFixedWidth(300)
        self.sidebar_frame.setStyleSheet("""
            QFrame {
                background-color: #2b3e50;
                border: none;
            }
        """)
        sidebar_layout = QVBoxLayout(self.sidebar_frame)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        # Sidebar Header
        header_label = QLabel("PYTHON\nTIMELINE")
        header_label.setAlignment(Qt.AlignCenter)
        header_label.setFont(QFont(self.font_family, 18, QFont.Bold))
        header_label.setStyleSheet("""
            QLabel {
                color: #ffffff;
                padding: 30px 0;
                background-color: #1e2b38;
                border-bottom: 1px solid #3e5871;
            }
        """)
        sidebar_layout.addWidget(header_label)

        # List Widget
        self.list_widget = QListWidget()
        self.list_widget.setFrameShape(QFrame.NoFrame)
        self.list_widget.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background-color: #2b3e50;
                outline: none;
                border: none;
            }}
            QListWidget::item {{
                color: #cfd8dc;
                padding: 15px 20px;
                border-bottom: 1px solid #34495e;
                font-family: "{self.font_family}";
                font-size: 14px;
            }}
            QListWidget::item:hover {{
                background-color: #34495e;
                color: #ffffff;
            }}
            QListWidget::item:selected {{
                background-color: #306998;  /* Python Blue */
                color: #ffffff;
                border-left: 5px solid #ffd43b; /* Python Yellow */
                padding-left: 15px; /* Adjust for border */
            }}
        """)
        sidebar_layout.addWidget(self.list_widget)

        main_layout.addWidget(self.sidebar_frame)

        # --- Right Panel: Content Area ---
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(20)
        
        # Content Card (White box effect)
        self.card = QFrame()
        self.card.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 15px;
                border: 1px solid #e1e4e8;
            }
        """)
        
        # Shadow for the card
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 20))
        shadow.setOffset(0, 5)
        self.card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(10)

        # Version Tag
        self.version_label = QLabel("VERSION")
        self.version_label.setStyleSheet("""
            background-color: #ffd43b; 
            color: #306998; 
            padding: 5px 10px; 
            border-radius: 5px; 
            font-weight: bold;
            font-size: 12px;
        """)
        self.version_label.setFixedWidth(120) # Limit width effectively makes it a tag
        self.version_label.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.version_label, alignment=Qt.AlignLeft)

        # Title Label
        self.title_label = QLabel("Title")
        self.title_label.setFont(QFont(self.font_family, 28, QFont.Bold))
        self.title_label.setWordWrap(True)
        self.title_label.setStyleSheet("color: #2b3e50; border: none;")
        card_layout.addWidget(self.title_label)

        # Date Label
        self.date_label = QLabel("Date")
        date_font = QFont(self.font_family, 14)
        date_font.setItalic(True)
        self.date_label.setFont(date_font)
        self.date_label.setStyleSheet("color: #7f8c8d; margin-bottom: 10px; border: none;")
        card_layout.addWidget(self.date_label)

        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: #eceff1; border: none; max-height: 1px;")
        card_layout.addWidget(line)

        # Description Text
        self.desc_text = QTextBrowser()
        self.desc_text.setFrameShape(QFrame.NoFrame)
        self.desc_text.setStyleSheet("border: none; background-color: transparent;")
        self.desc_text.setOpenExternalLinks(True)
        card_layout.addWidget(self.desc_text)

        content_layout.addWidget(self.card)
        main_layout.addWidget(content_widget)

        # Populate List
        self.populate_list()
        
        # Connect signal
        self.list_widget.currentRowChanged.connect(self.display_details)

        # Select first item by default
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)

    def populate_list(self):
        for item in python_history:
            # Using a monospaced-like format or just the version/date for the list
            display_text = f"{item['date']}\n{item['version']}"
            self.list_widget.addItem(display_text)

    def display_details(self, index):
        if index < 0 or index >= len(python_history):
            return

        data = python_history[index]
        
        self.version_label.setText(data['version'])
        self.title_label.setText(data['title'])
        self.date_label.setText(f"Released: {data['date']}")
        
        # Styling HTML content
        html_content = f"""
        <style>
            p {{
                font-family: '{self.font_family}'; 
                font-size: 18px; 
                line-height: 1.6; 
                color: #37474f;
            }}
        </style>
        <p>{data['description']}</p>
        """
        self.desc_text.setHtml(html_content)
