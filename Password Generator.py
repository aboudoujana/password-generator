import random
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QRadioButton,
    QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
    QCheckBox, QGridLayout, QSlider
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon


class Password_Generator(QWidget):
    def __init__(self):
        super().__init__()
        self.password_field = QLineEdit()
        self.password_copy = QPushButton("Copy")
        self.password_weak = QRadioButton("Weak")
        self.password_medium = QRadioButton("Medium")
        self.password_strong = QRadioButton("Strong")
        self.password_use_uppercase = QCheckBox("Use uppercase.")   
        self.password_use_lowercase = QCheckBox("Use lowercase.")        
        self.password_use_nums = QCheckBox("Use numbers.")        
        self.password_use_symbols = QCheckBox("Use symbols.")        
        self.password_slider = QSlider()
        self.password_display_length = QLabel("Length: 13")
        self.password_generate = QPushButton("Generate")
        self.init_ui()

    def init_ui(self):
        self.icon = QIcon("/home/aboudoujana/Desktop/Password Generator/stuff/password.png")
        self.setWindowIcon(self.icon)
        self.setWindowTitle("Password Generator")
        self.setGeometry((self.screen().size().width() - 500) // 2, (self.screen().size().height() - 400) // 2, 500, 400)
        self.setFixedSize(500, 400)
        self.password_main_layout = QVBoxLayout()
        self.password_strength_layout = QHBoxLayout()
        self.password_combinations_layout = QGridLayout()
        self.password_slider_layout = QHBoxLayout()
        self.password_field_layout = QHBoxLayout()
        self.setStyleSheet("""
    QWidget {
        background-color: #0a0a0a;
        color: #ffffff;
    }

    QLineEdit {
        background-color: #1a1a1a;
        color: #00fff5;
        font-size: 18px;
        font-weight: bold;
        border: 2px solid #00fff5;
        border-radius: 8px;
        padding: 10px;
    }

    QPushButton {
        background-color: #1a1a1a;
        color: #00fff5;
        font-size: 16px;
        font-weight: bold;
        border: 2px solid #00fff5;
        border-radius: 10px;
        padding: 12px;
        min-height: 40px;
    }

    QPushButton:hover {
        background-color: #00cccc;
        color: #0a0a0a;
        border-color: #00cccc;
    }

    QPushButton:pressed {
        background-color: #004d4d;
        color: #ffffff;
    }

    QRadioButton, QCheckBox {
        color: #ffffff;
        font-size: 14px;
        spacing: 8px;
    }

    QRadioButton::indicator, QCheckBox::indicator {
        width: 18px;
        height: 18px;
        border: 2px solid #00fff5;
        border-radius: 4px;
        background-color: #1a1a1a;
    }

    QRadioButton::indicator:checked, QCheckBox::indicator:checked {
        background-color: #00fff5;
    }

    QSlider::groove:horizontal {
        height: 6px;
        background: #1a1a1a;
        border-radius: 3px;
    }

    QSlider::handle:horizontal {
        background: #00fff5;
        width: 18px;
        height: 18px;
        margin: -6px 0;
        border-radius: 9px;
    }

    QLabel {
        color: #ffffff;
        font-size: 14px;
    }
""")
        self.password_slider.setOrientation(Qt.Horizontal)
        self.password_slider.setMinimum(8)
        self.password_slider.setMaximum(18)
        self.password_slider.setValue(13)
        self.password_field_layout.addWidget(self.password_field)
        self.password_field_layout.addWidget(self.password_copy)
        self.password_strength_layout.addWidget(self.password_weak)
        self.password_strength_layout.addWidget(self.password_medium)
        self.password_strength_layout.addWidget(self.password_strong)
        self.password_combinations_layout.addWidget(self.password_use_uppercase, 0, 0)
        self.password_combinations_layout.addWidget(self.password_use_lowercase, 0, 1)
        self.password_combinations_layout.addWidget(self.password_use_nums, 1, 0)
        self.password_combinations_layout.addWidget(self.password_use_symbols, 1, 1)
        self.password_slider_layout.addWidget(self.password_display_length)
        self.password_slider_layout.addWidget(self.password_slider)
        self.password_main_layout.addLayout(self.password_field_layout)
        self.password_main_layout.addLayout(self.password_strength_layout)
        self.password_main_layout.addLayout(self.password_combinations_layout)
        self.password_main_layout.addLayout(self.password_slider_layout)
        self.password_main_layout.addWidget(self.password_generate)
        self.setLayout(self.password_main_layout)
        self.password_main_layout.setSpacing(15)
        self.password_copy.clicked.connect(self.copy)
        self.password_weak.clicked.connect(self.weak_password)
        self.password_medium.clicked.connect(self.medium_password)
        self.password_strong.clicked.connect(self.strong_password)
        self.password_slider.valueChanged.connect(self.live_slider_value)
        self.password_generate.clicked.connect(self.generate)
        self.password_field.setPlaceholderText("Your password will appear here...")
        self.password_field.setReadOnly(True)


    def weak_password(self):
        self.password_slider.setValue(8)
        self.password_use_uppercase.setChecked(False)
        self.password_use_lowercase.setChecked(True)
        self.password_use_nums.setChecked(False)
        self.password_use_symbols.setChecked(False)

    def medium_password(self):
        self.password_slider.setValue(13)
        self.password_use_uppercase.setChecked(True)
        self.password_use_lowercase.setChecked(True)
        self.password_use_nums.setChecked(False)
        self.password_use_symbols.setChecked(False)

    def strong_password(self):
        self.password_slider.setValue(18)
        self.password_use_uppercase.setChecked(True)
        self.password_use_lowercase.setChecked(True)
        self.password_use_nums.setChecked(True)
        self.password_use_symbols.setChecked(True)

    def copy(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.password_field.text())

    def live_slider_value(self, value):
        self.password_display_length.setText(f"Length: {value}")

    def generate(self):
        characters = ""
        if self.password_use_uppercase.isChecked():
            characters += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if self.password_use_lowercase.isChecked():
            characters += "abcdefghijklmnopqrstuvwxyz"
        if self.password_use_nums.isChecked():
            characters += "0123456789"
        if self.password_use_symbols.isChecked():
            characters += "!@#$%^&*"
        if not characters:  # ← add this!
                self.password_field.setText("⚠️ Please select at least one option!")
                return   
        password = random.choices(characters, k=self.password_slider.value())
        password = "".join(password)
        self.password_field.setText(password)


def main():
    password_generator = QApplication(sys.argv)
    window = Password_Generator()
    window.show()
    sys.exit(password_generator.exec())

if __name__ == "__main__":
    main()