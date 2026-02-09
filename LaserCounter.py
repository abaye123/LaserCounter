# LaserCounter - Hebrew Letter Counter
# Date: 09/02/2026
# Email: cs@abaye.co

import os
import sys
import json
from datetime import datetime
from collections import Counter

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFileDialog, QMessageBox, QTextEdit,
    QGroupBox, QDialog, QCheckBox, QFormLayout, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QClipboard

# Constants
VERSION = "v1.0.0"
APP_DATA_DIR = os.path.join(os.environ.get('APPDATA', ''), 'LaserCounter') if os.name == 'nt' else os.path.join(os.path.expanduser('~'), '.config', 'LaserCounter')

if not os.path.exists(APP_DATA_DIR):
    os.makedirs(APP_DATA_DIR)

CONFIG_FILE = os.path.join(APP_DATA_DIR, "config.json")


def load_config():
    """Load configuration from file"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return get_default_config()
    return get_default_config()


def save_config(config):
    """Save configuration to file"""
    os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=4)


def get_default_config():
    """Get default configuration"""
    return {
        "include_hebrew": True,
        "include_english": False,
        "include_numbers": False,
        "include_special": "",
        "dark_mode": False
    }


class SettingsDialog(QDialog):
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config.copy()
        self.setWindowTitle("הגדרות מונה")
        self.setMinimumSize(500, 400)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Title
        title_label = QLabel("הגדרות ספירה")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        layout.addSpacing(10)
        
        # Settings group
        settings_group = QGroupBox("תווים לספירה במונה הראשי")
        settings_layout = QVBoxLayout()
        settings_group.setLayout(settings_layout)
        
        # Hebrew letters checkbox
        self.hebrew_check = QCheckBox("אותיות עבריות (א-ת)")
        self.hebrew_check.setChecked(self.config.get("include_hebrew", True))
        settings_layout.addWidget(self.hebrew_check)
        
        # English letters checkbox
        self.english_check = QCheckBox("אותיות אנגליות (A-Z, a-z)")
        self.english_check.setChecked(self.config.get("include_english", False))
        settings_layout.addWidget(self.english_check)
        
        # Numbers checkbox
        self.numbers_check = QCheckBox("ספרות (0-9)")
        self.numbers_check.setChecked(self.config.get("include_numbers", False))
        settings_layout.addWidget(self.numbers_check)
        
        # Special characters
        settings_layout.addSpacing(10)
        special_label = QLabel("תווים מיוחדים נוספים (למשל: @#$):")
        settings_layout.addWidget(special_label)
        
        self.special_text = QTextEdit()
        self.special_text.setPlaceholderText("הזן תווים מיוחדים שיכללו במונה הראשי...")
        self.special_text.setMaximumHeight(60)
        self.special_text.setText(self.config.get("include_special", ""))
        settings_layout.addWidget(self.special_text)
        
        layout.addWidget(settings_group)
        
        # Appearance group
        appearance_group = QGroupBox("מראה")
        appearance_layout = QVBoxLayout()
        appearance_group.setLayout(appearance_layout)
        
        self.dark_mode_check = QCheckBox("מצב כהה")
        self.dark_mode_check.setChecked(self.config.get("dark_mode", False))
        appearance_layout.addWidget(self.dark_mode_check)
        
        layout.addWidget(appearance_group)
        
        layout.addStretch()
        
        # Info label
        info_label = QLabel("💡 המונה הראשי יציג רק את התווים שנבחרו כאן.\nהפרטים הנוספים יכללו תמיד את כל הסטטיסטיקות.")
        info_label.setWordWrap(True)
        info_label.setStyleSheet("color: #666; font-size: 10pt;")
        layout.addWidget(info_label)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        layout.addLayout(buttons_layout)
        
        buttons_layout.addStretch()
        
        cancel_btn = QPushButton("ביטול")
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        save_btn = QPushButton("שמור")
        save_btn.clicked.connect(self.accept)
        save_btn.setDefault(True)
        buttons_layout.addWidget(save_btn)
    
    def get_settings(self):
        """Get current settings from dialog"""
        return {
            "include_hebrew": self.hebrew_check.isChecked(),
            "include_english": self.english_check.isChecked(),
            "include_numbers": self.numbers_check.isChecked(),
            "include_special": self.special_text.toPlainText().strip(),
            "dark_mode": self.dark_mode_check.isChecked()
        }


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("אודות")
        self.setFixedSize(400, 300)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        title_label = QLabel("LaserCounter")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        version_label = QLabel(VERSION)
        version_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(version_label)
        
        desc_label = QLabel("מונה אותיות עברי מתקדם")
        desc_label.setWordWrap(True)
        desc_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc_label)
        
        layout.addSpacing(20)
        
        about_label = QLabel(
            "מונה אותיות פשוט ויציב<br>"
            "עם תמיכה מלאה בעברית<br><br>"
            "תכונות:<br>"
            "• ספירת אותיות בלבד (ללא רווחים/פיסוק)<br>"
            "• פרטים נוספים: תווים, מילים ועוד<br>"
            "• הגדרות מותאמות אישית<br>"
            "• שמירה ללוח ולקובץ<br><br>"
            "abaye © 2026"
        )
        about_label.setWordWrap(True)
        about_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(about_label)
        
        layout.addStretch()
        
        close_btn = QPushButton("סגור")
        close_btn.clicked.connect(self.accept)
        close_btn.setDefault(True)
        
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.config = load_config()
        self.current_text = ""
        self.setWindowTitle(f"LaserCounter {VERSION}")
        self.setMinimumSize(800, 700)
        
        # Apply theme
        self.apply_theme()
        self.setup_ui()
    
    def apply_theme(self):
        """Apply light or dark theme"""
        if self.config.get("dark_mode", False):
            self.set_dark_mode()
        else:
            self.set_light_mode()
    
    def set_light_mode(self):
        """Set light theme"""
        light_style = """
        QMainWindow, QDialog {
            background-color: #f5f5f5;
        }
        QWidget {
            background-color: #f5f5f5;
        }
        QGroupBox {
            border: 1px solid #cccccc;
            border-radius: 5px;
            margin-top: 1ex;
            font-weight: bold;
            padding-top: 10px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            subcontrol-position: top center;
            padding: 0 3px;
        }
        QPushButton {
            background-color: #0d6efd;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 8px 15px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #0b5ed7;
        }
        QPushButton:pressed {
            background-color: #0a58ca;
        }
        QPushButton:disabled {
            background-color: #cccccc;
            color: #666666;
        }
        QTextEdit {
            background-color: white;
            border: 1px solid #cccccc;
            border-radius: 4px;
            padding: 5px;
        }
        """
        self.setStyleSheet(light_style)
    
    def set_dark_mode(self):
        """Set dark theme"""
        dark_style = """
        QMainWindow, QDialog {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QWidget {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QGroupBox {
            border: 1px solid #555555;
            border-radius: 5px;
            margin-top: 1ex;
            color: #ffffff;
            font-weight: bold;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            subcontrol-position: top center;
            padding: 0 3px;
        }
        QPushButton {
            background-color: #0d6efd;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 8px 15px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #0b5ed7;
        }
        QPushButton:pressed {
            background-color: #0a58ca;
        }
        QPushButton:disabled {
            background-color: #555555;
            color: #888888;
        }
        QTextEdit {
            background-color: #3d3d3d;
            color: #ffffff;
            border: 1px solid #555555;
            border-radius: 4px;
            padding: 5px;
        }
        QCheckBox {
            color: #ffffff;
        }
        QLabel {
            color: #ffffff;
        }
        """
        self.setStyleSheet(dark_style)
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_layout = QHBoxLayout()
        main_layout.addLayout(header_layout)
        
        title_label = QLabel("מונה אותיות עברי")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        about_btn = QPushButton("אודות")
        about_btn.clicked.connect(self.show_about)
        header_layout.addWidget(about_btn)
        
        settings_btn = QPushButton("הגדרות")
        settings_btn.clicked.connect(self.show_settings)
        header_layout.addWidget(settings_btn)
        
        main_layout.addSpacing(10)
        
        # Input group
        input_group = QGroupBox("קלט טקסט")
        input_layout = QVBoxLayout()
        input_group.setLayout(input_layout)
        
        # Buttons
        input_btn_layout = QHBoxLayout()
        input_layout.addLayout(input_btn_layout)
        
        paste_btn = QPushButton("הדבק מהלוח (Ctrl+V)")
        paste_btn.clicked.connect(self.paste_from_clipboard)
        paste_btn.setMinimumHeight(40)
        input_btn_layout.addWidget(paste_btn)
        
        load_file_btn = QPushButton("טען קובץ טקסט")
        load_file_btn.clicked.connect(self.load_text_file)
        load_file_btn.setMinimumHeight(40)
        input_btn_layout.addWidget(load_file_btn)
        
        # Text area
        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText("הדבק או הקלד טקסט כאן לספירה...\n\nניתן גם לטעון קובץ טקסט או להדביק ישירות מהלוח.")
        self.text_input.textChanged.connect(self.analyze_text)
        input_layout.addWidget(self.text_input)
        
        main_layout.addWidget(input_group)
        
        # Results group
        results_group = QGroupBox("תוצאות")
        results_layout = QVBoxLayout()
        results_group.setLayout(results_layout)
        
        # Main counter (large)
        main_counter_layout = QVBoxLayout()
        results_layout.addLayout(main_counter_layout)
        
        main_label = QLabel("מספר אותיות:")
        main_label.setAlignment(Qt.AlignCenter)
        main_label_font = QFont()
        main_label_font.setPointSize(12)
        main_label_font.setBold(True)
        main_label.setFont(main_label_font)
        main_counter_layout.addWidget(main_label)
        
        self.main_counter = QLabel("0")
        self.main_counter.setAlignment(Qt.AlignCenter)
        counter_font = QFont()
        counter_font.setPointSize(48)
        counter_font.setBold(True)
        self.main_counter.setFont(counter_font)
        self.main_counter.setStyleSheet("color: #0d6efd; padding: 20px;")
        main_counter_layout.addWidget(self.main_counter)
        
        # Additional details (smaller)
        details_scroll = QScrollArea()
        details_scroll.setWidgetResizable(True)
        details_scroll.setMaximumHeight(200)
        
        details_widget = QWidget()
        details_layout = QVBoxLayout(details_widget)
        
        details_title = QLabel("פרטים נוספים:")
        details_title_font = QFont()
        details_title_font.setPointSize(10)
        details_title_font.setBold(True)
        details_title.setFont(details_title_font)
        details_layout.addWidget(details_title)
        
        self.details_label = QLabel()
        self.details_label.setWordWrap(True)
        details_font = QFont()
        details_font.setPointSize(9)
        self.details_label.setFont(details_font)
        details_layout.addWidget(self.details_label)
        
        details_layout.addStretch()
        details_scroll.setWidget(details_widget)
        results_layout.addWidget(details_scroll)
        
        main_layout.addWidget(results_group)
        
        # Action buttons
        action_layout = QHBoxLayout()
        main_layout.addLayout(action_layout)
        
        action_layout.addStretch()
        
        clear_btn = QPushButton("נקה הכל")
        clear_btn.clicked.connect(self.clear_all)
        action_layout.addWidget(clear_btn)
        
        copy_result_btn = QPushButton("העתק תוצאה ללוח")
        copy_result_btn.clicked.connect(self.copy_to_clipboard)
        action_layout.addWidget(copy_result_btn)
        
        save_md_btn = QPushButton("שמור לקובץ MD")
        save_md_btn.clicked.connect(self.save_to_markdown)
        action_layout.addWidget(save_md_btn)
        
        action_layout.addStretch()
        
        # Initialize with empty analysis
        self.analyze_text()
    
    def paste_from_clipboard(self):
        """Paste text from clipboard"""
        clipboard = QApplication.clipboard()
        text = clipboard.text()
        
        if text:
            self.text_input.setPlainText(text)
        else:
            QMessageBox.information(self, "לוח ריק", "אין טקסט בלוח ההעתקה")
    
    def load_text_file(self):
        """Load text from file"""
        file_path = QFileDialog.getOpenFileName(
            self, "בחר קובץ טקסט",
            os.path.expanduser("~"),
            "Text files (*.txt);;All files (*.*)"
        )[0]
        
        if not file_path:
            return
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            self.text_input.setPlainText(text)
        except Exception as e:
            QMessageBox.critical(self, "שגיאה", f"שגיאה בטעינת קובץ:\n{str(e)}")
    
    def is_hebrew_letter(self, char):
        """Check if character is Hebrew letter"""
        return '\u0590' <= char <= '\u05FF'
    
    def is_english_letter(self, char):
        """Check if character is English letter"""
        return ('a' <= char.lower() <= 'z')
    
    def is_digit(self, char):
        """Check if character is a digit"""
        return char.isdigit()
    
    def analyze_text(self):
        """Analyze the text and update display"""
        text = self.text_input.toPlainText()
        self.current_text = text
        
        # Main counter - based on config
        main_count = 0
        include_hebrew = self.config.get("include_hebrew", True)
        include_english = self.config.get("include_english", False)
        include_numbers = self.config.get("include_numbers", False)
        include_special = self.config.get("include_special", "")
        
        for char in text:
            counted = False
            
            if include_hebrew and self.is_hebrew_letter(char):
                main_count += 1
                counted = True
            
            if not counted and include_english and self.is_english_letter(char):
                main_count += 1
                counted = True
            
            if not counted and include_numbers and self.is_digit(char):
                main_count += 1
                counted = True
            
            if not counted and include_special and char in include_special:
                main_count += 1
        
        self.main_counter.setText(str(main_count))
        
        # Detailed statistics (always show all)
        total_chars = len(text)
        total_chars_no_spaces = len(text.replace(' ', '').replace('\n', '').replace('\t', ''))
        total_chars_no_whitespace = len(''.join(text.split()))
        
        # Count Hebrew letters
        hebrew_count = sum(1 for c in text if self.is_hebrew_letter(c))
        
        # Count English letters
        english_count = sum(1 for c in text if self.is_english_letter(c))
        
        # Count digits
        digit_count = sum(1 for c in text if self.is_digit(c))
        
        # Count spaces and whitespace
        space_count = text.count(' ')
        newline_count = text.count('\n')
        tab_count = text.count('\t')
        total_whitespace = space_count + newline_count + tab_count
        
        # Count words
        words = text.split()
        word_count = len(words)
        
        # Count lines
        lines = text.split('\n')
        line_count = len(lines)
        
        # Count punctuation
        punctuation = '.,;:!?-()[]{}"\''
        punctuation_count = sum(1 for c in text if c in punctuation)
        
        # Most common characters
        char_counter = Counter(text)
        most_common = char_counter.most_common(5)
        most_common_str = ", ".join([f"'{c}' ({count})" for c, count in most_common if c not in [' ', '\n', '\t']])
        
        # Build details text
        details = f"""
<b>סך התווים:</b> {total_chars:,}
<b>תווים ללא רווחים:</b> {total_chars_no_spaces:,}
<b>תווים ללא רווחים לבנים:</b> {total_chars_no_whitespace:,}

<b>אותיות עבריות:</b> {hebrew_count:,}
<b>אותיות אנגליות:</b> {english_count:,}
<b>ספרות:</b> {digit_count:,}

<b>מילים:</b> {word_count:,}
<b>שורות:</b> {line_count:,}

<b>רווחים:</b> {space_count:,}
<b>שורות חדשות:</b> {newline_count:,}
<b>טאבים:</b> {tab_count:,}
<b>סה"כ רווחים לבנים:</b> {total_whitespace:,}

<b>סימני פיסוק:</b> {punctuation_count:,}

<b>תווים נפוצים:</b> {most_common_str if most_common_str else 'אין'}
        """.strip()
        
        self.details_label.setText(details)
    
    def clear_all(self):
        """Clear all text"""
        self.text_input.clear()
    
    def copy_to_clipboard(self):
        """Copy main result to clipboard"""
        main_count = self.main_counter.text()
        
        clipboard = QApplication.clipboard()
        clipboard.setText(main_count)
        
        QMessageBox.information(self, "הועתק ללוח", f"מספר האותיות ({main_count}) הועתק ללוח ההעתקה")
    
    def save_to_markdown(self):
        """Save results to markdown file"""
        if not self.current_text:
            QMessageBox.information(self, "אין טקסט", "אין טקסט לשמירה")
            return
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        default_filename = f"letter_count_{timestamp}.md"
        default_path = os.path.join(os.path.expanduser("~"), "Downloads", default_filename)
        
        file_path = QFileDialog.getSaveFileName(
            self, "שמור תוצאות",
            default_path,
            "Markdown files (*.md);;All files (*.*)"
        )[0]
        
        if not file_path:
            return
        
        try:
            main_count = self.main_counter.text()
            details_text = self.details_label.text().replace('<b>', '**').replace('</b>', '**')
            
            # Create markdown content
            md_content = f"""# תוצאות ספירת אותיות

**תאריך:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}

---

## מספר אותיות ראשי: {main_count}

---

## פרטים נוספים

{details_text}

---

## הטקסט המקורי

```
{self.current_text}
```

---

*נוצר באמצעות LaserCounter {VERSION}*
"""
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(md_content)
            
            QMessageBox.information(self, "נשמר בהצלחה", f"התוצאות נשמרו בהצלחה:\n{file_path}")
        
        except Exception as e:
            QMessageBox.critical(self, "שגיאה", f"שגיאה בשמירת קובץ:\n{str(e)}")
    
    def show_settings(self):
        """Show settings dialog"""
        dialog = SettingsDialog(self.config, self)
        if dialog.exec():
            self.config = dialog.get_settings()
            save_config(self.config)
            
            # Apply theme change
            self.apply_theme()
            
            # Re-analyze text with new settings
            self.analyze_text()
            
            QMessageBox.information(self, "הגדרות נשמרו", "ההגדרות נשמרו בהצלחה")
    
    def show_about(self):
        """Show about dialog"""
        dialog = AboutDialog(self)
        dialog.exec()


def main():
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.RightToLeft)
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
