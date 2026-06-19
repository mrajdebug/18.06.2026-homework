import os
os.system ("cls")

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton, QLineEdit
)
from PyQt5.QtGui import QFont
import random


app = QApplication([])


oyna = QWidget()
oyna.setWindowTitle("Personal info")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #fcfcf7;")

font1 = QFont("Comic Sans MS", 20)

line1 = QLineEdit(oyna)
line1.setGeometry(25, 120, 355, 50)
line1.setStyleSheet("""
                   font-size: 28px;
                   background-color: white;
                   border: 2px solid black;
""")
line1.setPlaceholderText("Parol...")

text = QLabel(oyna)
text.setText("Parol kiriting")
text.setGeometry(25, 60, 355, 50)
text.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   color: black;
                   background-color: white;
                   border-radius: 0px;
                   border: 2px solid black;
""")


def tekshirish():
    kiritilgan_parol = line1.text()

    if kiritilgan_parol == "12345":
        text.setText("Parol to`g`ri")
        text.setGeometry(25, 60, 355, 50)
        text.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
                   color: black;
                   background-color: white;
                   border-radius: 0px;
                   border: 2px solid black;
        """)

    else:
        text.setText("Parol noto`g`ri")
        text.setGeometry(25, 60, 355, 50)
        text.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
                   color: black;
                   background-color: white;
                   border-radius: 0px;
                   border: 2px solid black;
        """)


btn = QPushButton(oyna)
btn.setText("Parol tekshirish")
btn.setGeometry(112, 200, 180, 50)
btn.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn.clicked.connect(tekshirish)

oyna.show()
app.exec()