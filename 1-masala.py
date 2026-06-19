import os
os.system ("cls")

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton
)
from PyQt5.QtGui import QFont
import random

app = QApplication([])


oyna = QWidget()
oyna.setWindowTitle("Random generator")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #faf205;")



font1 = QFont("Comic Sans MS", 20)

text1 = QLabel(oyna)
text1.setText("0")
text1.setGeometry(160, 50, 80, 60)
text1.setStyleSheet("""
    font-size: 40px;
    font-weight: bold;
                    color: green; 
                    font-weight: bold;
                    background-color: #02f5f5;
                    border-radius: 0px;
                    border: 2px solid black
                    """)
text1.setFont(font1)



def random_chiqish():
    tasodifiy = random.randint(1, 100)
    text1.setText(str(tasodifiy))

btn = QPushButton(oyna)
btn.setText("Random son")
btn.setGeometry(120, 145, 150, 80)
btn.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;    
                   border: 2px solid black;
""")   
btn.clicked.connect(random_chiqish)





oyna.show()
app.exec_()