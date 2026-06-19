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
oyna.setGeometry(1400, 200, 405, 500) 
oyna.setStyleSheet("background-color: #f8f9fa;")

font1 = QFont("Comic Sans MS", 20)


text1 = QPushButton(oyna)
text1.setText("0")
text1.setGeometry(142, 50, 120, 60) 
text1.setStyleSheet("""
    font-size: 30px;
    font-weight: bold;
    color: #212529;                  
    background-color: #ffffff;       
    border-radius: 10px;             
    border: 2px solid #dee2e6;       
""")

def oshirish():
    son1 = int(text1.text()) + 1
    text1.setText(str(son1))

def ayirish():
    son1 = int(text1.text()) - 1
    text1.setText(str(son1))


btn1 = QPushButton(oyna)
btn1.setText("+1")
btn1.setGeometry(102, 150, 95, 55) 
btn1.setStyleSheet("""
    font-size: 22px;
    font-weight: bold;
    color: white;
    background-color: #2b9348;       
    border-radius: 10px;
""")
btn1.clicked.connect(oshirish)


btn2 = QPushButton(oyna)
btn2.setText("-1")
btn2.setGeometry(207, 150, 95, 55) 
btn2.setStyleSheet("""
    font-size: 22px;
    font-weight: bold;
    color: white;
    background-color: #e63946;       
    border-radius: 10px;
""")
btn2.clicked.connect(ayirish)


oyna.show()
app.exec_()