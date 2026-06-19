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

text = QLabel(oyna)
text.setText("Rangni o`zgartir")
text.setGeometry(52, 80, 300, 60)
text.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   color: white;
                   background-color: black;
                   border-radius: 0px;
                   border: 2px solid white;
""")

def rangni_ozgartirish():
    ranglar_ruyhati = ["blue", "green", "red", "yellow", "orange"]
    tasodifiy_rang = random.choice(ranglar_ruyhati)

    text.setStyleSheet(f"""
    font-size: 20px;
    font-weight: bold;
                   color: {tasodifiy_rang};
                   background-color: black;
                   border-radius: 0px;
                   border: 2px solid white;
    """)

btn = QPushButton(oyna)
btn.setText("Rangni ozgartiring")
btn.setGeometry(102, 200, 200, 50)
btn.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn.clicked.connect(rangni_ozgartirish)


oyna.show()
app.exec_()