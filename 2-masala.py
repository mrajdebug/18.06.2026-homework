import os
os.system ("cls")

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton
)
from PyQt5.QtGui import QFont


app = QApplication([])


oyna = QWidget()
oyna.setWindowTitle("Personal info")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #f5f5f2;")

font1 = QFont("Comic Sans MS", 20)

text1 = QLabel(oyna)
text1.setText("Personal information")
text1.setGeometry(110, 50, 220, 120)
text1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                    color: white;
                    font-weight: bold;
                    background-color: #0a0a0a;
                    border-radius: 20px;
                    border: 2px solid black
""")
text1.setFont(font1)

def ism_chiqar():
    text1.setText("Ism: Abdullo")

def familiya_chiqar():
    text1.setText("Familiya: Jumaev")

def sana_chiqar():
    text1.setText("Sana: 13.02.2008")

btn1 = QPushButton(oyna)
btn1.setText("Ism")
btn1.setGeometry(180, 190, 70, 50)
btn1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #fcfc05;
                   border-radius: 0px;    
                   border: 2px solid black;
""")   
btn1.clicked.connect(ism_chiqar)

btn2 = QPushButton(oyna)
btn2.setText("Familiya")
btn2.setGeometry(165, 260, 100, 50)
btn2.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #fcfc05;
                   border-radius: 0px;    
                   border: 2px solid black;
""")   
btn2.clicked.connect(familiya_chiqar)

btn3 = QPushButton(oyna)
btn3.setText("Sana")
btn3.setGeometry(180, 330, 70, 50)
btn3.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #fcfc05;
                   border-radius: 0px;    
                   border: 2px solid black;
""")   
btn3.clicked.connect(sana_chiqar)






oyna.show()
app.exec_()