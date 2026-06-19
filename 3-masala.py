import os
os.system ("cls")

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton, QLineEdit
)
from PyQt5.QtGui import QFont


app = QApplication([])


oyna = QWidget()
oyna.setWindowTitle("Personal info")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #fcfcf7;")

font1 = QFont("Comic Sans MS", 20)


line1 = QLineEdit(oyna)
line1.setGeometry(25, 20, 355, 50)
line1.setStyleSheet("""
                   font-size: 28px;
                   background-color: white;
                   border: 2px solid black;
""")
line1.setPlaceholderText("Birinchi son...")


line2 = QLineEdit(oyna)
line2.setGeometry(25, 90, 355, 50)
line2.setStyleSheet("""
                   font-size: 28px;
                   background-color: white;
                   border: 2px solid black;
""")
line2.setPlaceholderText("Ikkinchi son...")

text1_natija = QLabel(oyna)
text1_natija.setText("Javob: ")
text1_natija.setGeometry(25, 160, 355, 60)
text1_natija.setStyleSheet("""
    font-size: 25px;
    font-weight: bold;
    color: black;
    background-color: #e8f5e9;
    border: 2px solid #22c70c;
""")

def qoshish():
    son1 = float(line1.text())
    son2 = float(line2.text())
    natija = son1 + son2
    text1_natija.setText(str(natija))

def ayirish():
    son1 = float(line1.text())
    son2 = float(line2.text())
    natija = son1 - son2
    text1_natija.setText(str(natija))

def kopaytirish():
    son1 = float(line1.text())
    son2 = float(line2.text())
    natija = son1 * son2
    text1_natija.setText(str(natija))

def bolish():
    son1 = float(line1.text())
    son2 = float(line2.text())
    natija = son1 / son2
    text1_natija.setText(str(natija))

btn1 = QPushButton(oyna)
btn1.setText("+")
btn1.setGeometry(25, 250, 170, 30)
btn1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn1.clicked.connect(qoshish)

btn2 = QPushButton(oyna)
btn2.setText("-")
btn2.setGeometry(210, 250, 170, 30)
btn2.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn2.clicked.connect(ayirish)

btn3 = QPushButton(oyna)
btn3.setText("*")
btn3.setGeometry(25, 290, 170, 30)
btn3.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn3.clicked.connect(kopaytirish)


btn4 = QPushButton(oyna)
btn4.setText("/")
btn4.setGeometry(210, 290, 170, 30)
btn4.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
                   background-color: #0330fc;
                   border-radius: 0px;
                   border: 2px solid black;
""")
btn4.clicked.connect(bolish)
    







oyna.show()
app.exec()